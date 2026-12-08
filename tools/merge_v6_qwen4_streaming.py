#!/usr/bin/env python3
"""Low-RAM (< 8 GB), zero-swap shard-by-shard GPU streaming LoRA merger for Qwen4-35B-A3B.

Merges:
  1. Base `Qwen/Qwen4-35B-A3B` (33 safetensors shards, multimodal `Qwen4MoeForConditionalGeneration`,
     including untouched `visual`, `mtp`, and 20.5B layer-2 Engram / PLE tables)
  2. Stage-2 256-expert LoRA (`pifreak/sand3d-khr-qwen4-35b-a3b-v6-sft-lora`, 660 tensors:
     500 2D Linear tensors + 160 nested 3D `ParamWrapper` routed-expert tensors)
  3. Optional Stage-3 Dr.GRPO LoRA (`pifreak/sand3d-khr-qwen4-35b-a3b-v6-lora`, 500 2D Linear tensors)

Key invariants:
  - Sequential two-pass rounding identical to `peft==0.22.0`'s `merge_and_unload()`:
    Pass 1 merges Stage-2 into BF16 base weights (rounding to BF16, matching the exact weights
    Stage-3 trained on), then Pass 2 merges Stage-3 on top of that BF16 state.
  - Reads `r`, `lora_alpha`, `use_rslora`, `rank_pattern`, `alpha_pattern`, `fan_in_fan_out`,
    and `target_parameters` dynamically from each `adapter_config.json`.
  - Maps `AutoModelForCausalLM` PEFT prefixes (`base_model.model.model.layers.*`) cleanly onto
    `Qwen4MoeForConditionalGeneration` base checkpoint keys (`model.language_model.layers.*`)
    as well as pure CausalLM checkpoints (`model.layers.*`).
  - Resolves nested `ParamWrapper` `.base_layer.` chains deterministically from the ordering in
    `adapter_config.json["target_parameters"]`.
  - Copies all unadapted tensors (`visual`, `mtp`, 20.5B Engram tables, norms, router gates)
    byte-for-byte untouched without dtype round-trips.
  - Asserts `0` unmatched adapter keys independently for Stage-2 and Stage-3.

Modes:
  - `--self-test`: Builds a miniature multi-shard Qwen4 MoE checkpoint, runs `peft==0.22.0`'s own
    two-stage `PeftModel` + `merge_and_unload()` (testing both `use_rslora=False` and `use_rslora=True`
    with non-zero `lora_B`), runs this streaming merger, and asserts `max_abs_diff == 0.0` across
    every 2D Linear, 3D `ParamWrapper`, and untouched tensor.
  - `--dry-run-hub`: Validates 100% key + shape compatibility against live Hugging Face Hub headers
    (`Qwen/Qwen4-35B-A3B` + `v6-sft-lora` [+ optional `v6-lora`]) via HTTP Range requests without
    downloading the 112 GB base shards.
  - Full merge: Streams shard-by-shard from local dir or HF Hub snapshot into `--out-dir`.
"""

from __future__ import annotations

import argparse
import gc
import json
import math
import os
import shutil
import struct
import tempfile
import time
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import torch
from safetensors import safe_open
from safetensors.torch import save_file

# Matches `peft.tuners.lora.layer.ALLOWED_COMPUTE_DTYPES` in peft==0.22.0
PEFT_ALLOWED_COMPUTE_DTYPES = (torch.float16, torch.bfloat16, torch.float32)


@dataclass(frozen=True)
class AdapterOp:
    """Resolved single LoRA delta operation targeting one base checkpoint tensor."""

    adapter_label: str
    base_key: str
    lora_a_key: str
    lora_b_key: str
    scaling: float
    is_param_wrapper: bool
    fan_in_fan_out: bool
    r: int


def compute_lora_scaling(
    cfg: dict[str, Any],
    module_key: str,
) -> tuple[int, float]:
    """Compute `(r, scaling)` from `adapter_config.json`, honoring `use_rslora` and patterns."""
    r_default = int(cfg["r"])
    alpha_default = float(cfg["lora_alpha"])
    use_rslora = bool(cfg.get("use_rslora", False))

    rank_pattern = cfg.get("rank_pattern") or {}
    alpha_pattern = cfg.get("alpha_pattern") or {}

    r_val = r_default
    for pat, pat_r in rank_pattern.items():
        if pat in module_key:
            r_val = int(pat_r)
            break

    alpha_val = alpha_default
    for pat, pat_a in alpha_pattern.items():
        if pat in module_key:
            alpha_val = float(pat_a)
            break

    scaling = (alpha_val / math.sqrt(r_val)) if use_rslora else (alpha_val / r_val)
    return r_val, float(scaling)


def _build_param_wrapper_depth_map(target_parameters: list[str] | None) -> dict[str, list[str]]:
    """Group `target_parameters` by module suffix in the exact order PEFT wrapped them.

    In `peft==0.22.0`, wrapping `K` parameters `[p_0, p_1, ..., p_{K-1}]` on the same module
    (e.g. `mlp.experts.gate_up_proj` then `mlp.experts.down_proj`) nests earlier `ParamWrapper`s
    inside `.base_layer` of later `ParamWrapper`s:
      - depth `d = 0` (no `.base_layer`) -> `p_{K - 1}` (`down_proj`)
      - depth `d = 1` (`.base_layer`)    -> `p_{K - 2}` (`gate_up_proj`)
      - general depth `d`                -> `p_{K - 1 - d}`
    """
    grouped: dict[str, list[str]] = {}
    for entry in target_parameters or []:
        if "." not in entry:
            raise ValueError(f"Expected '<module_suffix>.<param_name>' in target_parameters, got: {entry!r}")
        mod_suffix, param_name = entry.rsplit(".", 1)
        grouped.setdefault(mod_suffix, []).append(param_name)
    return grouped


def _resolve_base_prefix_candidates(stripped_path: str) -> list[str]:
    """Generate candidate base tensor prefixes bridging CausalLM and ConditionalGeneration."""
    candidates = [stripped_path]
    if stripped_path.startswith("model.layers."):
        candidates.append("model.language_model.layers." + stripped_path[len("model.layers.") :])
    elif stripped_path.startswith("model.language_model.layers."):
        candidates.append("model.layers." + stripped_path[len("model.language_model.layers.") :])
    elif stripped_path.startswith("layers."):
        candidates.append("model.layers." + stripped_path[len("layers.") :])
        candidates.append("model.language_model.layers." + stripped_path[len("layers.") :])
    elif stripped_path.startswith("model.embed_tokens."):
        candidates.append("model.language_model.embed_tokens." + stripped_path[len("model.embed_tokens.") :])
    elif stripped_path.startswith("model.norm."):
        candidates.append("model.language_model.norm." + stripped_path[len("model.norm.") :])
    return candidates


def resolve_adapter_plan(
    adapter_label: str,
    adapter_cfg: dict[str, Any],
    adapter_tensor_shapes: dict[str, list[int]],
    base_weight_map: dict[str, str],
    base_tensor_shapes: dict[str, list[int]] | None = None,
) -> dict[str, AdapterOp]:
    """Map every tensor in an adapter onto its exact base tensor key and assert 0 unmatched keys."""
    fan_in_fan_out = bool(adapter_cfg.get("fan_in_fan_out", False))
    pw_groups = _build_param_wrapper_depth_map(adapter_cfg.get("target_parameters"))

    lora_a_keys: dict[str, str] = {}
    lora_b_keys: dict[str, str] = {}
    other_keys: list[str] = []

    for k in adapter_tensor_shapes:
        if k.endswith(".lora_A.weight"):
            prefix = k[: -len(".lora_A.weight")]
            lora_a_keys[prefix] = k
        elif k.endswith(".lora_B.weight"):
            prefix = k[: -len(".lora_B.weight")]
            lora_b_keys[prefix] = k
        elif ".lora_A." in k or ".lora_B." in k:
            # e.g. `.lora_A.default.weight`
            parts = k.split(".")
            idx = parts.index("lora_A") if "lora_A" in parts else parts.index("lora_B")
            prefix = ".".join(parts[:idx])
            if "lora_A" in parts:
                lora_a_keys[prefix] = k
            else:
                lora_b_keys[prefix] = k
        else:
            other_keys.append(k)

    if other_keys:
        raise ValueError(f"[{adapter_label}] Unexpected non-LoRA keys in adapter: {other_keys[:10]}")

    if set(lora_a_keys.keys()) != set(lora_b_keys.keys()):
        only_a = sorted(set(lora_a_keys) - set(lora_b_keys))
        only_b = sorted(set(lora_b_keys) - set(lora_a_keys))
        raise ValueError(f"[{adapter_label}] Mismatched lora_A/lora_B prefixes: only_A={only_a}, only_B={only_b}")

    consumed_adapter_keys: set[str] = set()
    ops_by_base_key: dict[str, AdapterOp] = {}

    for raw_prefix in sorted(lora_a_keys.keys()):
        a_key = lora_a_keys[raw_prefix]
        b_key = lora_b_keys[raw_prefix]
        a_shape = adapter_tensor_shapes[a_key]
        b_shape = adapter_tensor_shapes[b_key]

        if not raw_prefix.startswith("base_model.model."):
            raise ValueError(f"[{adapter_label}] Expected 'base_model.model.' prefix on {raw_prefix!r}")
        stripped = raw_prefix[len("base_model.model.") :]

        # Count trailing `.base_layer` segments (used by nested `ParamWrapper`s)
        depth = 0
        mod_path = stripped
        while mod_path.endswith(".base_layer"):
            mod_path = mod_path[: -len(".base_layer")]
            depth += 1

        # Check if `mod_path` matches any `target_parameters` module suffix (e.g. `mlp.experts`)
        matched_pw_group: tuple[str, list[str]] | None = None
        for pw_mod_suffix, param_list in pw_groups.items():
            if mod_path.endswith("." + pw_mod_suffix) or mod_path == pw_mod_suffix:
                matched_pw_group = (pw_mod_suffix, param_list)
                break

        resolved_base_key: str | None = None
        is_pw = False

        if matched_pw_group is not None:
            _, param_list = matched_pw_group
            k_count = len(param_list)
            if depth >= k_count:
                raise ValueError(
                    f"[{adapter_label}] ParamWrapper depth {depth} >= {k_count} for {raw_prefix!r} ({param_list})"
                )
            param_name = param_list[k_count - 1 - depth]
            is_pw = True
            for cand_mod in _resolve_base_prefix_candidates(mod_path):
                cand_key = f"{cand_mod}.{param_name}"
                if cand_key in base_weight_map:
                    resolved_base_key = cand_key
                    break
        else:
            if depth != 0:
                raise ValueError(
                    f"[{adapter_label}] Unexpected `.base_layer` depth={depth} on non-ParamWrapper {raw_prefix!r}"
                )
            for cand_mod in _resolve_base_prefix_candidates(mod_path):
                cand_key = f"{cand_mod}.weight"
                if cand_key in base_weight_map:
                    resolved_base_key = cand_key
                    break

        if resolved_base_key is None:
            raise KeyError(
                f"[{adapter_label}] Unmatched adapter prefix {raw_prefix!r} (mod_path={mod_path!r}, depth={depth})"
            )

        if resolved_base_key in ops_by_base_key:
            raise ValueError(
                f"[{adapter_label}] Duplicate adapter mapping onto base key {resolved_base_key!r}"
            )

        r_val, scaling = compute_lora_scaling(adapter_cfg, resolved_base_key)

        # Validate dimensions upfront
        if is_pw:
            if a_shape[0] % r_val != 0 or b_shape[1] != a_shape[0]:
                raise ValueError(
                    f"[{adapter_label}] Invalid ParamWrapper shapes for {resolved_base_key}: "
                    f"A={a_shape}, B={b_shape}, r={r_val}"
                )
            num_experts = a_shape[0] // r_val
            in_feat = a_shape[1]
            out_feat = b_shape[0]
            if base_tensor_shapes and resolved_base_key in base_tensor_shapes:
                b_sh = base_tensor_shapes[resolved_base_key]
                expected_swapped = [num_experts, out_feat, in_feat]
                expected_unswapped = [num_experts, in_feat, out_feat]
                if b_sh != expected_swapped and b_sh != expected_unswapped:
                    raise ValueError(
                        f"[{adapter_label}] Base shape mismatch on {resolved_base_key}: "
                        f"base={b_sh}, expected {expected_swapped} or {expected_unswapped}"
                    )
        else:
            if a_shape[0] != r_val or b_shape[1] != r_val:
                raise ValueError(
                    f"[{adapter_label}] Invalid 2D LoRA rank for {resolved_base_key}: "
                    f"A={a_shape}, B={b_shape}, expected r={r_val}"
                )
            expected_2d = [a_shape[1], b_shape[0]] if fan_in_fan_out else [b_shape[0], a_shape[1]]
            if base_tensor_shapes and resolved_base_key in base_tensor_shapes:
                b_sh = base_tensor_shapes[resolved_base_key]
                if b_sh != expected_2d:
                    raise ValueError(
                        f"[{adapter_label}] Base shape mismatch on {resolved_base_key}: "
                        f"base={b_sh}, expected {expected_2d}"
                    )

        ops_by_base_key[resolved_base_key] = AdapterOp(
            adapter_label=adapter_label,
            base_key=resolved_base_key,
            lora_a_key=a_key,
            lora_b_key=b_key,
            scaling=scaling,
            is_param_wrapper=is_pw,
            fan_in_fan_out=fan_in_fan_out,
            r=r_val,
        )
        consumed_adapter_keys.add(a_key)
        consumed_adapter_keys.add(b_key)

    unmatched = set(adapter_tensor_shapes.keys()) - consumed_adapter_keys
    if unmatched:
        raise RuntimeError(
            f"[{adapter_label}] {len(unmatched)} unmatched adapter tensor keys: {sorted(unmatched)[:10]}"
        )

    return ops_by_base_key


def apply_peft_lora_delta_inplace(
    weight: torch.Tensor,
    lora_a: torch.Tensor,
    lora_b: torch.Tensor,
    op: AdapterOp,
    compute_device: torch.device,
) -> torch.Tensor:
    """Apply one LoRA delta matching `peft==0.22.0` `merge_and_unload(safe_merge=False)` bit-for-bit."""
    orig_device = weight.device
    w = weight.to(compute_device, copy=True)
    wa = lora_a.to(compute_device)
    wb = lora_b.to(compute_device)

    if not op.is_param_wrapper:
        # Matches `peft.tuners.lora.layer.Linear.get_delta_weight` + `Linear.merge(safe_merge=False)`
        cast_to_fp32 = compute_device.type == "cpu" and (
            wb.dtype == torch.float16 or wb.dtype == torch.bfloat16
        )
        orig_ab_dtype = wb.dtype
        if cast_to_fp32:
            wa = wa.float()
            wb = wb.float()
        delta = wb @ wa
        if op.fan_in_fan_out:
            delta = delta.T
        delta.mul_(op.scaling)
        if cast_to_fp32:
            delta = delta.to(dtype=orig_ab_dtype)
        w.add_(delta)
    else:
        # Matches `peft.tuners.lora.layer.ParamWrapper.get_delta_weight` + `ParamWrapper.merge(safe_merge=False)`
        num_experts = wa.shape[0] // op.r
        if num_experts == 1:
            delta = (wb @ wa) * op.scaling
        else:
            wa_3d = wa.reshape(num_experts, op.r, wa.shape[-1])
            wb_3d = wb.reshape(wb.shape[0], op.r, num_experts)
            # Determine swap vs transposed directly from base tensor shape `(E, O, I)` vs `(E, I, O)`
            out_feat = wb.shape[0]
            in_feat = wa.shape[-1]
            if w.shape == (num_experts, out_feat, in_feat):
                delta = torch.einsum("o r e, e r i -> e o i", wb_3d, wa_3d)
            elif w.shape == (num_experts, in_feat, out_feat):
                delta = torch.einsum("o r e, e r i -> e i o", wb_3d, wa_3d)
            else:
                raise ValueError(
                    f"[{op.adapter_label}] Unexpected 3D base tensor shape {tuple(w.shape)} "
                    f"for A={tuple(wa.shape)}, B={tuple(wb.shape)}"
                )
            delta.mul_(op.scaling)

        if w.dtype in PEFT_ALLOWED_COMPUTE_DTYPES:
            delta = delta.to(w.device, w.dtype)
        else:
            delta = delta.to(w.device)
        w.add_(delta)

    if not torch.isfinite(w).all():
        raise ValueError(f"[{op.adapter_label}] Non-finite values detected after merging {op.base_key}")

    return w.to(orig_device)


def _read_local_safetensors_shapes(st_path: Path) -> tuple[dict[str, list[int]], dict[str, str]]:
    shapes: dict[str, list[int]] = {}
    with safe_open(str(st_path), framework="pt", device="cpu") as f:
        metadata = f.metadata() or {}
        for k in f.keys():
            shapes[k] = list(f.get_slice(k).get_shape())
    return shapes, metadata


def _fetch_remote_safetensors_header(repo_id: str, filename: str, revision: str | None = None) -> dict[str, Any]:
    """Read ONLY the JSON header of a remote Hub `.safetensors` file via HTTP Range request."""
    from huggingface_hub import get_token, hf_hub_url

    url = hf_hub_url(repo_id=repo_id, filename=filename, revision=revision)
    token = get_token()
    base_headers = {"Authorization": f"Bearer {token}"} if token else {}

    req = urllib.request.Request(url, headers={**base_headers, "Range": "bytes=0-65535"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        chunk = resp.read()

    header_len = struct.unpack("<Q", chunk[:8])[0]
    if header_len + 8 > len(chunk):
        req2 = urllib.request.Request(url, headers={**base_headers, "Range": f"bytes=0-{header_len + 15}"})
        with urllib.request.urlopen(req2, timeout=60) as resp2:
            chunk = resp2.read()

    return json.loads(chunk[8 : 8 + header_len])


def _resolve_repo_or_dir_file(source: str, filename: str, revision: str | None = None) -> Path:
    p = Path(source)
    if p.exists():
        target = p / filename
        if not target.exists():
            raise FileNotFoundError(f"Missing {target}")
        return target
    from huggingface_hub import hf_hub_download

    return Path(hf_hub_download(repo_id=source, filename=filename, revision=revision))


def run_dry_run_hub(
    base_repo: str,
    sft_repo: str,
    rlvr_repo: str | None = None,
    base_revision: str | None = None,
) -> None:
    """Zero-download Hub metadata verification across all base shards and adapters."""
    t0 = time.time()
    print(f"[dry-run-hub] Inspecting base index: {base_repo} (rev={base_revision or 'main'})")
    idx_path = _resolve_repo_or_dir_file(base_repo, "model.safetensors.index.json", revision=base_revision)
    idx_data = json.loads(idx_path.read_text(encoding="utf-8"))
    weight_map: dict[str, str] = idx_data["weight_map"]
    shards = sorted(set(weight_map.values()))
    print(f"[dry-run-hub] Base index loaded: {len(weight_map)} tensors across {len(shards)} shards.")

    # Fetch remote headers for all 33 shards (~1.5 MB total network traffic vs 112 GB weights)
    base_shapes: dict[str, list[int]] = {}
    base_dtypes: dict[str, str] = {}
    base_path = Path(base_repo)
    for shard in shards:
        if base_path.exists() and (base_path / shard).exists():
            sh, _ = _read_local_safetensors_shapes(base_path / shard)
            base_shapes.update(sh)
        else:
            hdr = _fetch_remote_safetensors_header(base_repo, shard, revision=base_revision)
            for k, meta in hdr.items():
                if k == "__metadata__":
                    continue
                base_shapes[k] = list(meta["shape"])
                base_dtypes[k] = str(meta["dtype"])

    def _inspect_adapter(label: str, repo_or_dir: str) -> dict[str, AdapterOp]:
        cfg_path = _resolve_repo_or_dir_file(repo_or_dir, "adapter_config.json")
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        p = Path(repo_or_dir)
        if p.exists() and (p / "adapter_model.safetensors").exists():
            a_shapes, _ = _read_local_safetensors_shapes(p / "adapter_model.safetensors")
        else:
            hdr = _fetch_remote_safetensors_header(repo_or_dir, "adapter_model.safetensors")
            a_shapes = {k: list(v["shape"]) for k, v in hdr.items() if k != "__metadata__"}
        ops = resolve_adapter_plan(label, cfg, a_shapes, weight_map, base_shapes)
        n_pw = sum(1 for op in ops.values() if op.is_param_wrapper)
        n_lin = len(ops) - n_pw
        sample_scale = next(iter(ops.values())).scaling if ops else 0.0
        print(
            f"[dry-run-hub] {label} ({repo_or_dir}): "
            f"{len(a_shapes)}/{len(a_shapes)} adapter tensors matched (0 unmatched!) -> "
            f"{len(ops)} base tensors ({n_lin} 2D Linear + {n_pw} 3D ParamWrapper), "
            f"r={cfg['r']}, alpha={cfg['lora_alpha']}, use_rslora={cfg.get('use_rslora', False)}, "
            f"scale={sample_scale}"
        )
        return ops

    sft_ops = _inspect_adapter("stage2-sft", sft_repo)
    rlvr_ops: dict[str, AdapterOp] = {}
    if rlvr_repo:
        rlvr_ops = _inspect_adapter("stage3-rlvr", rlvr_repo)

    adapted_union = set(sft_ops) | set(rlvr_ops)
    untouched = sorted(set(weight_map) - adapted_union)
    untouched_prefixes = {}
    for k in untouched:
        top = ".".join(k.split(".")[:2])
        untouched_prefixes[top] = untouched_prefixes.get(top, 0) + 1

    print(
        f"[dry-run-hub] Untouched tensors preserved byte-for-byte: {len(untouched)}/{len(weight_map)} "
        f"({untouched_prefixes})"
    )
    print(f"[dry-run-hub] PASS in {time.time() - t0:.2f}s.")


def stream_merge_checkpoint(
    base_source: str,
    sft_source: str,
    out_dir: Path,
    rlvr_source: str | None = None,
    base_revision: str | None = None,
    device_str: str = "auto",
) -> None:
    """Stream-merge base checkpoint + Stage-2 SFT (+ optional Stage-3 RLVR) shard-by-shard."""
    t0 = time.time()
    if device_str == "auto":
        compute_device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    else:
        compute_device = torch.device(device_str)

    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"[merge] Compute device: {compute_device} | Output: {out_dir}")

    # Resolve base index & support files
    base_dir = Path(base_source)
    is_local_base = base_dir.exists()
    idx_file = _resolve_repo_or_dir_file(base_source, "model.safetensors.index.json", revision=base_revision)
    idx_data = json.loads(idx_file.read_text(encoding="utf-8"))
    weight_map: dict[str, str] = idx_data["weight_map"]
    shards = sorted(set(weight_map.values()))

    # Resolve Stage-2 SFT adapter files
    sft_cfg_path = _resolve_repo_or_dir_file(sft_source, "adapter_config.json")
    sft_st_path = _resolve_repo_or_dir_file(sft_source, "adapter_model.safetensors")
    sft_cfg = json.loads(sft_cfg_path.read_text(encoding="utf-8"))
    sft_shapes, _ = _read_local_safetensors_shapes(sft_st_path)
    sft_ops = resolve_adapter_plan("stage2-sft", sft_cfg, sft_shapes, weight_map)
    print(f"[merge] Stage-2 SFT verified: {len(sft_shapes)} adapter keys -> {len(sft_ops)} base tensors (0 unmatched).")

    # Resolve optional Stage-3 RLVR adapter files
    rlvr_st_path: Path | None = None
    rlvr_ops: dict[str, AdapterOp] = {}
    if rlvr_source:
        rlvr_cfg_path = _resolve_repo_or_dir_file(rlvr_source, "adapter_config.json")
        rlvr_st_path = _resolve_repo_or_dir_file(rlvr_source, "adapter_model.safetensors")
        rlvr_cfg = json.loads(rlvr_cfg_path.read_text(encoding="utf-8"))
        rlvr_shapes, _ = _read_local_safetensors_shapes(rlvr_st_path)
        rlvr_ops = resolve_adapter_plan("stage3-rlvr", rlvr_cfg, rlvr_shapes, weight_map)
        print(
            f"[merge] Stage-3 RLVR verified: {len(rlvr_shapes)} adapter keys -> "
            f"{len(rlvr_ops)} base tensors (0 unmatched)."
        )

    # Copy non-safetensors metadata/tokenizer/config files first
    if is_local_base:
        # Recurse into subfolders (e.g. Qwen4's `tokenizer-compat/` holds the real tokenizer.json + merges.txt
        # that llama.cpp's converter needs); skip hidden dirs such as the `.cache/` written by `hf download`.
        for item in base_dir.rglob("*"):
            rel = item.relative_to(base_dir)
            if any(part.startswith(".") for part in rel.parts) or not item.is_file():
                continue
            if item.name.endswith(".safetensors"):
                continue
            dest = out_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, dest)
    else:
        from huggingface_hub import HfApi, hf_hub_download

        api = HfApi()
        repo_files = api.list_repo_files(repo_id=base_source, revision=base_revision)
        for fname in repo_files:
            if fname.endswith(".safetensors") or fname.startswith("."):
                continue
            dl = Path(hf_hub_download(repo_id=base_source, filename=fname, revision=base_revision))
            dest = out_dir / fname
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dl, dest)

    shutil.copy2(idx_file, out_dir / "model.safetensors.index.json")

    applied_sft: set[str] = set()
    applied_rlvr: set[str] = set()
    untouched_count = 0

    with safe_open(str(sft_st_path), framework="pt", device="cpu") as sft_reader:
        rlvr_ctx = (
            safe_open(str(rlvr_st_path), framework="pt", device="cpu")
            if rlvr_st_path is not None
            else tempfile.NamedTemporaryFile(delete=True)  # dummy context placeholder when unused
        )
        with rlvr_ctx as rlvr_reader:
            for shard_idx, shard_name in enumerate(shards, start=1):
                st0 = time.time()
                shard_path = (
                    (base_dir / shard_name)
                    if is_local_base
                    else _resolve_repo_or_dir_file(base_source, shard_name, revision=base_revision)
                )
                out_shard_path = out_dir / shard_name

                out_tensors: dict[str, torch.Tensor] = {}
                shard_sft_hits = 0
                shard_rlvr_hits = 0

                with safe_open(str(shard_path), framework="pt", device="cpu") as base_reader:
                    orig_meta = base_reader.metadata() or {"format": "pt"}
                    if "format" not in orig_meta:
                        orig_meta = {**orig_meta, "format": "pt"}

                    for key in base_reader.keys():
                        tensor = base_reader.get_tensor(key)
                        sft_op = sft_ops.get(key)
                        rlvr_op = rlvr_ops.get(key)

                        if sft_op is None and rlvr_op is None:
                            # Byte-for-byte untouched preservation (visual, mtp, 20.5B Engram, routers, norms)
                            out_tensors[key] = tensor
                            untouched_count += 1
                            continue

                        if sft_op is not None:
                            la = sft_reader.get_tensor(sft_op.lora_a_key)
                            lb = sft_reader.get_tensor(sft_op.lora_b_key)
                            tensor = apply_peft_lora_delta_inplace(tensor, la, lb, sft_op, compute_device)
                            applied_sft.add(sft_op.lora_a_key)
                            applied_sft.add(sft_op.lora_b_key)
                            shard_sft_hits += 1
                            del la, lb

                        if rlvr_op is not None:
                            la2 = rlvr_reader.get_tensor(rlvr_op.lora_a_key)
                            lb2 = rlvr_reader.get_tensor(rlvr_op.lora_b_key)
                            tensor = apply_peft_lora_delta_inplace(tensor, la2, lb2, rlvr_op, compute_device)
                            applied_rlvr.add(rlvr_op.lora_a_key)
                            applied_rlvr.add(rlvr_op.lora_b_key)
                            shard_rlvr_hits += 1
                            del la2, lb2

                        out_tensors[key] = tensor

                save_file(out_tensors, str(out_shard_path), metadata=orig_meta)
                del out_tensors
                gc.collect()
                if compute_device.type == "cuda":
                    torch.cuda.empty_cache()

                print(
                    f"[merge] [{shard_idx:02d}/{len(shards):02d}] {shard_name} "
                    f"(sft={shard_sft_hits}, rlvr={shard_rlvr_hits}) saved in {time.time() - st0:.2f}s"
                )

    if len(applied_sft) != len(sft_shapes):
        missing = sorted(set(sft_shapes) - applied_sft)
        raise RuntimeError(f"[merge] Stage-2 keys never applied ({len(missing)}): {missing[:10]}")
    if rlvr_source and len(applied_rlvr) != len(rlvr_shapes):
        missing2 = sorted(set(rlvr_shapes) - applied_rlvr)
        raise RuntimeError(f"[merge] Stage-3 keys never applied ({len(missing2)}): {missing2[:10]}")

    print(
        f"[merge] DONE in {time.time() - t0:.2f}s | "
        f"Stage-2 keys applied: {len(applied_sft)}/{len(sft_shapes)} | "
        f"Stage-3 keys applied: {len(applied_rlvr)}/{len(rlvr_shapes) if rlvr_source else 0} | "
        f"Untouched tensors: {untouched_count}"
    )


def run_self_test() -> None:
    """End-to-end exactness test against `peft==0.22.0`'s native `merge_and_unload()` (`max_abs_diff == 0.0`)."""
    from peft import LoraConfig, PeftModel, get_peft_model

    class TinyExperts(torch.nn.Module):
        def __init__(self, num_experts: int, hidden: int, inter: int) -> None:
            super().__init__()
            # Exact layout of Qwen4MoeExperts: (E, 2*inter, hidden) and (E, hidden, inter)
            self.gate_up_proj = torch.nn.Parameter(torch.randn(num_experts, 2 * inter, hidden))
            self.down_proj = torch.nn.Parameter(torch.randn(num_experts, hidden, inter))

    class TinyLinearAttn(torch.nn.Module):
        def __init__(self, hidden: int) -> None:
            super().__init__()
            self.in_proj_qkv = torch.nn.Linear(hidden, hidden * 2, bias=False)
            self.in_proj_z = torch.nn.Linear(hidden, hidden, bias=False)
            self.out_proj = torch.nn.Linear(hidden, hidden, bias=False)

    class TinySharedExpert(torch.nn.Module):
        def __init__(self, hidden: int, inter: int) -> None:
            super().__init__()
            self.gate_proj = torch.nn.Linear(hidden, inter, bias=False)
            self.up_proj = torch.nn.Linear(hidden, inter, bias=False)
            self.down_proj = torch.nn.Linear(inter, hidden, bias=False)

    class TinyMlp(torch.nn.Module):
        def __init__(self, num_experts: int, hidden: int, inter: int) -> None:
            super().__init__()
            self.gate = torch.nn.Linear(hidden, num_experts, bias=False)
            self.experts = TinyExperts(num_experts, hidden, inter)
            self.shared_expert = TinySharedExpert(hidden, inter)
            self.shared_expert_gate = torch.nn.Linear(hidden, 1, bias=False)

    class TinyLayer(torch.nn.Module):
        def __init__(self, num_experts: int, hidden: int, inter: int) -> None:
            super().__init__()
            self.linear_attn = TinyLinearAttn(hidden)
            self.mlp = TinyMlp(num_experts, hidden, inter)
            self.input_layernorm = torch.nn.Parameter(torch.ones(hidden))

    class TinyTextBackbone(torch.nn.Module):
        def __init__(self, num_experts: int = 4, hidden: int = 64, inter: int = 32) -> None:
            super().__init__()
            self.embed_tokens = torch.nn.Embedding(128, hidden)
            self.per_layer_token_embd = torch.nn.Embedding(256, hidden)  # 20.5B Engram stand-in
            self.layers = torch.nn.ModuleList([TinyLayer(num_experts, hidden, inter) for _ in range(2)])
            self.norm = torch.nn.Parameter(torch.ones(hidden))

    class TinyConfig(dict):
        def __getattr__(self, item: str) -> Any:
            try:
                return self[item]
            except KeyError as exc:
                raise AttributeError(item) from exc

    class TinyCausalLM(torch.nn.Module):
        """Matches `AutoModelForCausalLM` (`model.layers.*`) used during HF SFT + Dr.GRPO training."""

        def __init__(self) -> None:
            super().__init__()
            self.config = TinyConfig(_name_or_path="tiny-qwen4", use_return_dict=True)
            self.model = TinyTextBackbone()
            self.lm_head = torch.nn.Linear(64, 128, bias=False)

        def prepare_inputs_for_generation(self, *args: Any, **kwargs: Any) -> dict[str, Any]:
            return {}

    class TinyConditionalGeneration(torch.nn.Module):
        """Matches `Qwen/Qwen4-35B-A3B` base checkpoint (`model.language_model.layers.*` + `model.visual.*` + `mtp.*`)."""

        def __init__(self, causal: TinyCausalLM) -> None:
            super().__init__()
            self.model = torch.nn.Module()
            self.model.language_model = causal.model
            self.model.visual = torch.nn.Linear(32, 64, bias=True)
            self.mtp = torch.nn.Linear(64, 64, bias=False)
            self.lm_head = causal.lm_head

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    for s2_rslora, s3_rslora in [(False, False), (True, False), (False, True)]:
        torch.manual_seed(42)
        causal_base = TinyCausalLM().to(device=device, dtype=torch.bfloat16)
        cond_base = TinyConditionalGeneration(causal_base).to(device=device, dtype=torch.bfloat16)

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            base_dir = tmp_path / "base"
            sft_dir = tmp_path / "sft"
            rlvr_dir = tmp_path / "rlvr"
            out_dir = tmp_path / "merged"
            base_dir.mkdir()

            # Save multi-shard base checkpoint in `Qwen4MoeForConditionalGeneration` layout (including visual, mtp, Engram)
            full_sd = {k: v.detach().cpu().clone() for k, v in cond_base.state_dict().items()}
            untouched_before = {
                k: v.clone()
                for k, v in full_sd.items()
                if "visual" in k or "mtp" in k or "per_layer_token_embd" in k or ".gate." in k
            }
            keys_all = sorted(full_sd.keys())
            mid = len(keys_all) // 2
            shard1 = {k: full_sd[k] for k in keys_all[:mid]}
            shard2 = {k: full_sd[k] for k in keys_all[mid:]}
            save_file(shard1, str(base_dir / "model-00001-of-00002.safetensors"), metadata={"format": "pt"})
            save_file(shard2, str(base_dir / "model-00002-of-00002.safetensors"), metadata={"format": "pt"})
            weight_map = {
                **{k: "model-00001-of-00002.safetensors" for k in shard1},
                **{k: "model-00002-of-00002.safetensors" for k in shard2},
            }
            (base_dir / "model.safetensors.index.json").write_text(
                json.dumps({"metadata": {"total_size": 0}, "weight_map": weight_map}, indent=2),
                encoding="utf-8",
            )
            (base_dir / "config.json").write_text(json.dumps({"model_type": "qwen4_moe"}), encoding="utf-8")

            # Stage 2: Wrap `TinyCausalLM` (`model.layers.*`) with BOTH 2D Linear + nested 3D ParamWrapper experts
            s2_cfg = LoraConfig(
                r=8,
                lora_alpha=16,
                use_rslora=s2_rslora,
                lora_dropout=0.0,
                bias="none",
                target_modules=["in_proj_qkv", "in_proj_z", "out_proj", "gate_proj", "up_proj", "down_proj"],
                target_parameters=["mlp.experts.gate_up_proj", "mlp.experts.down_proj"],
                exclude_modules=r".*(visual|mtp|\bgate\b|shared_expert_gate).*",
            )
            peft_s2 = get_peft_model(causal_base, s2_cfg)
            # Randomize BOTH lora_A and lora_B in float32 so deltas are non-zero (default lora_B is zero!)
            with torch.no_grad():
                for name, p in peft_s2.named_parameters():
                    if "lora_A" in name or "lora_B" in name:
                        p.data = torch.randn_like(p.data, dtype=torch.float32) * 0.25
            peft_s2.save_pretrained(str(sft_dir))

            # Reload via `PeftModel.from_pretrained` + `merge_and_unload()` identically to `hf_train_sand3d_v6_rlvr.py`
            causal_ref = TinyCausalLM().to(device=device, dtype=torch.bfloat16)
            cond_ref = TinyConditionalGeneration(causal_ref).to(device=device, dtype=torch.bfloat16)
            cond_ref.load_state_dict({k: v.to(device) for k, v in full_sd.items()})

            ref_s2 = PeftModel.from_pretrained(causal_ref, str(sft_dir))
            causal_ref = ref_s2.merge_and_unload()

            # Stage 3: Attach non-expert Dr.GRPO LoRA (`include_experts=False`), randomize non-zero lora_B, merge
            s3_cfg = LoraConfig(
                r=8,
                lora_alpha=20,
                use_rslora=s3_rslora,
                lora_dropout=0.0,
                bias="none",
                target_modules=["in_proj_qkv", "in_proj_z", "out_proj", "gate_proj", "up_proj", "down_proj"],
                exclude_modules=r".*(visual|mtp|\bgate\b|shared_expert_gate).*",
            )
            peft_s3 = get_peft_model(causal_ref, s3_cfg)
            with torch.no_grad():
                for name, p in peft_s3.named_parameters():
                    if "lora_A" in name or "lora_B" in name:
                        p.data = torch.randn_like(p.data, dtype=torch.float32) * 0.20
            peft_s3.save_pretrained(str(rlvr_dir))

            # Reference ground truth via PEFT's own `merge_and_unload()`
            causal_ref_clean = peft_s3.merge_and_unload()
            cond_ref.model.language_model = causal_ref_clean.model
            cond_ref.lm_head = causal_ref_clean.lm_head
            expected_sd = {k: v.detach().cpu() for k, v in cond_ref.state_dict().items()}

            # Run our shard-by-shard streaming merger
            stream_merge_checkpoint(
                base_source=str(base_dir),
                sft_source=str(sft_dir),
                rlvr_source=str(rlvr_dir),
                out_dir=out_dir,
                device_str=str(device),
            )

            # Verify EVERY single tensor across all shards has max_abs_diff == 0.0 and exact raw bytes
            actual_sd: dict[str, torch.Tensor] = {}
            for sh_name in ["model-00001-of-00002.safetensors", "model-00002-of-00002.safetensors"]:
                with safe_open(str(out_dir / sh_name), framework="pt", device="cpu") as f:
                    assert (f.metadata() or {}).get("format") == "pt", "Missing safetensors pt metadata"
                    for k in f.keys():
                        actual_sd[k] = f.get_tensor(k)

            assert set(actual_sd.keys()) == set(expected_sd.keys()), "Key set mismatch"
            max_diff_global = 0.0
            for k in sorted(expected_sd.keys()):
                exp = expected_sd[k]
                act = actual_sd[k]
                assert exp.shape == act.shape and exp.dtype == act.dtype, f"Shape/dtype mismatch on {k}"
                diff = float((exp.float() - act.float()).abs().max().item())
                max_diff_global = max(max_diff_global, diff)
                if diff != 0.0:
                    raise AssertionError(f"Non-zero diff on {k}: max_abs_diff={diff}")
                if k in untouched_before:
                    assert bytes(act.untyped_storage()) == bytes(untouched_before[k].untyped_storage()), (
                        f"Untouched tensor {k} bytes altered!"
                    )

            print(
                f"[self-test] PASS (s2_rslora={s2_rslora}, s3_rslora={s3_rslora}, device={device}) | "
                f"checked {len(expected_sd)} tensors (2D Linear + nested 3D ParamWrapper + untouched visual/mtp/Engram) | "
                f"max_abs_diff == {max_diff_global:.1f}"
            )


def main() -> None:
    ap = argparse.ArgumentParser(description="Streaming shard-by-shard LoRA merger for Qwen4-35B-A3B")
    ap.add_argument("--self-test", action="store_true", help="Run exactness unit test against peft==0.22.0")
    ap.add_argument("--dry-run-hub", action="store_true", help="Verify 0 unmatched keys against live HF Hub headers")
    ap.add_argument("--base", default="Qwen/Qwen4-35B-A3B", help="Base HF repo ID or local directory")
    ap.add_argument("--base-revision", default=None, help="Optional git revision for base repo")
    ap.add_argument(
        "--sft-lora",
        default="pifreak/sand3d-khr-qwen4-35b-a3b-v6-sft-lora",
        help="Stage-2 SFT LoRA HF repo ID or local directory",
    )
    ap.add_argument(
        "--rlvr-lora",
        default=None,
        help="Optional Stage-3 Dr.GRPO LoRA HF repo ID or local directory (e.g. pifreak/sand3d-khr-qwen4-35b-a3b-v6-lora)",
    )
    ap.add_argument("--out-dir", type=Path, default=None, help="Output directory for merged safetensors checkpoint")
    ap.add_argument("--device", default="auto", choices=["auto", "cuda", "cpu"], help="Compute device for delta math")
    args = ap.parse_args()

    if args.self_test:
        run_self_test()
        return

    if args.dry_run_hub:
        run_dry_run_hub(
            base_repo=args.base,
            sft_repo=args.sft_lora,
            rlvr_repo=args.rlvr_lora,
            base_revision=args.base_revision,
        )
        return

    if args.out_dir is None:
        ap.error("--out-dir is required unless --self-test or --dry-run-hub is set.")

    stream_merge_checkpoint(
        base_source=args.base,
        sft_source=args.sft_lora,
        rlvr_source=args.rlvr_lora,
        out_dir=args.out_dir,
        base_revision=args.base_revision,
        device_str=args.device,
    )


if __name__ == "__main__":
    main()
