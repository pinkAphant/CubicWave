# /// script
# requires-python = "==3.13.*"
# dependencies = [
#   "torch>=2.10",
#   "transformers>=5.26.0",
#   "trl>=1.19.0",
#   "peft>=0.22.0",
#   "bitsandbytes>=0.50.0",
#   "flash-linear-attention>=0.6.0",
#   "datasets",
#   "accelerate",
#   "huggingface_hub",
#   "tiktoken",
#   "xgrammar",
#   "sentencepiece",
#   "protobuf",
#   "gguf",
#   "bpy>=5.2,<5.4",
#   "sand3d==1.7.0",
# ]
# ///
"""Sand3D-KHR v6 2-Stage SFT + Anti-Reward-Hacking Dr.GRPO RLVR Trainer
for `Qwen/Qwen3.5-9B` (`--stage a`) and `Qwen/Qwen4-35B-A3B` (`--stage b`).

Architecture-hardened for 2026 Qwen3.5 / Qwen4 hybrid Gated-DeltaNet + Sparse-Attention + MoE:
- Pins Python 3.13 (`cp313-manylinux_2_28_x86_64` prebuilt wheels for `torch`, `bpy`, `sand3d==1.7.0`, `tiktoken`, `bitsandbytes`).
- Uses `transformers>=5.26.0` + `trust_remote_code=True` (`Qwen3_5ForConditionalGeneration` / `Qwen4MoeForConditionalGeneration`).
- Offloads unused `visual` ViT encoder and `mtp` module to CPU / frees VRAM so `Qwen/Qwen4-35B-A3B`
  (`35B + 20B n-gram + 2B MTP = 57B` BF16 params) fits comfortably inside a single 141 GB H200 with `paged_adamw_8bit`.
- Targets language-model linear projections (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`,
  `out_proj`, `gate_proj`, `up_proj`, `down_proj`) while explicitly excluding `visual`, `mtp`, `indexer`,
  `hyper_connection`, and MoE router gates (`mlp.gate`, `shared_expert_gate`).
- Pushes the SFT LoRA checkpoint to Hugging Face Hub *before* starting `Dr.GRPO` RLVR (`loss_type="dr_grpo"`),
  so SFT weights are permanently safe even if RL tuning stops early.

Usage on Hugging Face Jobs (`h200` @ $5.00/hr):
  # 1. 5-minute ($0.40) end-to-end smoke check on Qwen4-35B-A3B (SFT + live bpy Dr.GRPO):
  hf jobs uv run --python 3.13 --flavor h200 --timeout 30m --detach --secrets HF_TOKEN tools/hf_train_sand3d_v6_rlvr.py -- --stage b --smoke

  # 2. Full Stage A (`Qwen/Qwen3.5-9B` SFT + Dr.GRPO + BF16 merge + Q8_0 GGUF for ZeroGPU & 12 GB 4070S):
  hf jobs uv run --python 3.13 --flavor h200 --timeout 2h --detach --secrets HF_TOKEN tools/hf_train_sand3d_v6_rlvr.py -- --stage a

  # 3. Full Stage B (`Qwen/Qwen4-35B-A3B` SFT + Dr.GRPO LoRA + GGUF/adapter export):
  hf jobs uv run --python 3.13 --flavor h200 --timeout 3h --detach --secrets HF_TOKEN tools/hf_train_sand3d_v6_rlvr.py -- --stage b
"""
from __future__ import annotations

import argparse
import gc
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

os.environ.setdefault("HF_XET_HIGH_PERFORMANCE", "1")
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

import torch
from datasets import load_dataset
from huggingface_hub import HfApi, hf_hub_download
from peft import LoraConfig, PeftModel, get_peft_model, prepare_model_for_kbit_training
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from trl import GRPOConfig, GRPOTrainer, SFTConfig, SFTTrainer

LORA_SFT_SYSTEM = (
    "You write deterministic `sand3d` 1.7.0 Python CAD programs in integer millimetres "
    "(seat lowest base at z=0, give every primitive a unique descriptive name and >=10mm thickness, "
    "carve cavities with `s3d.cut` or `s3d.shell`, and connect every part flush at 0mm contact). "
    "Commit directly to concrete dimensions for terse briefs, unpack parts as separate arguments to "
    "`s3d.assembly(id, *parts)` or `s3d.group(name, *parts)`, and return valid Python defining `def build():`."
)

_BANNED = re.compile(r"\b(never|don't|do not|cannot|can't|avoid|prohibited|forbidden)\b", re.IGNORECASE)
assert _BANNED.search(LORA_SFT_SYSTEM) is None, "LORA_SFT_SYSTEM violated positive-prose contract!"

CODE_FENCE_RE = re.compile(r"```(?:python)?\s*\n([\s\S]*?)```", re.IGNORECASE)

STAGE_DEFAULTS = {
    "a": {
        "base": "Qwen/Qwen3.5-9B",
        "out": "pifreak/sand3d-khr-qwen3.5-9b-v6",
        "public_model": "pifreak/Qwen3.5-9B-Sand3D-KHR",
        "lora_r": 64,
        "lora_alpha": 128,
        "s1_bs": 4,
        "s1_ga": 4,
        "s2_bs": 2,
        "s2_ga": 4,
        "s1_lr": 1.5e-4,
        "s2_lr": 5e-5,
        "grpo_lr": 5e-6,
        "grpo_steps": 120,
        "export_merged_bf16": True,
        "export_gguf": True,
    },
    "b": {
        "base": "Qwen/Qwen4-35B-A3B",
        "out": "pifreak/sand3d-khr-qwen4-35b-a3b-v6",
        "public_model": "pifreak/Qwen4-35B-A3B-Sand3D-KHR",
        "lora_r": 32,
        "lora_alpha": 64,
        "s1_bs": 2,
        "s1_ga": 8,
        "s2_bs": 1,
        "s2_ga": 8,
        "s1_lr": 1.0e-4,
        "s2_lr": 4e-5,
        "grpo_lr": 3e-6,
        "grpo_steps": 100,
        "export_merged_bf16": False,  # 57B BF16 = 114 GB; push fast LoRA adapter by default (enable with --merge-bf16)
        "export_gguf": False,
    },
}


# Subprocess worker executed in isolated Python/bpy process so CSG crashes or timeouts never poison CUDA state
_BPY_REWARD_SUBPROCESS = r"""
import importlib.util, json, signal, sys, tempfile
from pathlib import Path

def _alarm_handler(signum, frame):
    raise TimeoutError("per-item 6s bpy timeout")

HAS_ALARM = hasattr(signal, "SIGALRM")
if HAS_ALARM:
    signal.signal(signal.SIGALRM, _alarm_handler)

bundle_dir = Path(sys.argv[1])
in_json = Path(sys.argv[2])
out_json = Path(sys.argv[3])

if bundle_dir.is_dir():
    sys.path.insert(0, str(bundle_dir))

import bpy, bmesh, sand3d as s3d
from sand3d import joints as s3d_J
from sand3d.urdf import Mechanism as s3d_Mechanism

try:
    import export_khr
    import verify_kit
    HAS_KHR = True
except Exception:
    HAS_KHR = False

payload = json.loads(in_json.read_text(encoding="utf-8"))
results = []

with tempfile.TemporaryDirectory() as td_s:
    td = Path(td_s)
    for idx, item in enumerate(payload):
        code = item.get("code") or ""
        want_dims = item.get("dims_mm")
        want_joints = sorted(item.get("joints") or [])
        prog_p = td / f"roll_{idx}.py"
        glb_p = td / f"roll_{idx}.glb"
        prog_p.write_text(code, encoding="utf-8")
        problems = []
        try:
            if HAS_ALARM:
                signal.alarm(6)
            s3d.empty_scene()
            spec = importlib.util.spec_from_file_location(f"r_{idx}", prog_p)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            if not hasattr(mod, "build"):
                results.append({"exec_ok": False, "problems": ["missing build()"]})
                continue
            obj = mod.build()
            s3d.at(obj, z=0)
            try:
                _zlo = s3d.bbox(obj, "-Z").origin[2]
                if abs(_zlo) > 1e-4:
                    s3d.at(obj, z=-_zlo)
            except Exception:
                pass
            bpy.context.view_layer.update()
            root_ob = getattr(obj, "root", obj)
            mech = s3d_Mechanism(root_ob)
            mech.check()

            mesh_objs = [o for o in bpy.data.objects if o.type == "MESH"]
            part_count = len(mesh_objs)
            tri_count = 0
            total_vol = 0.0
            g_lo = [1e18, 1e18, 1e18]
            g_hi = [-1e18, -1e18, -1e18]
            has_default_mat = False
            has_dup_suffix = False
            for o in mesh_objs:
                if any(o.name.endswith(f".{n:03d}") for n in range(1, 50)):
                    has_dup_suffix = True
                if not o.data.materials:
                    has_default_mat = True
                bm = bmesh.new()
                bm.from_mesh(o.data)
                bm.transform(o.matrix_world)
                bmesh.ops.triangulate(bm, faces=bm.faces[:])
                tri_count += len(bm.faces)
                total_vol += abs(bm.calc_volume(signed=True))
                for v in bm.verts:
                    for k in range(3):
                        if v.co[k] < g_lo[k]: g_lo[k] = v.co[k]
                        if v.co[k] > g_hi[k]: g_hi[k] = v.co[k]
                bm.free()

            if part_count == 0 or tri_count == 0 or g_lo[0] > g_hi[0]:
                results.append({"exec_ok": False, "problems": ["empty_mesh"]})
                continue

            if has_default_mat:
                problems.append("kit_default material")
            if has_dup_suffix:
                problems.append("duplicate .NNN names")
            if abs(g_lo[2]) > 5.0:
                problems.append(f"world floor Z={g_lo[2]:.1f} mm")

            spans = sorted(round(max(g_hi[k] - g_lo[k], 1.0), 2) for k in range(3))
            fill_ratio = round(min(1.0, total_vol / max(spans[0] * spans[1] * spans[2], 1.0)), 4)

            if want_dims and len(want_dims) == 3:
                sw = sorted(float(x) for x in want_dims)
                tol = max(12.0, 0.04 * max(sw))
                if any(abs(spans[k] - sw[k]) > tol for k in range(3)):
                    problems.append(f"world sorted extents {spans} mm != target {sw} mm")

            mech_joints = []
            for b in mech.bodies:
                for jd in s3d_J.joints_of(b):
                    if jd.get("name"):
                        mech_joints.append(jd["name"])
            exported_joints = sorted(set(mech_joints))

            if HAS_KHR:
                try:
                    summary = export_khr.export_piece(obj, glb_p)
                    exported_joints = sorted(summary.get("joints") or exported_joints)
                    _, _, errs = verify_kit.read_glb(glb_p)
                    problems.extend(f"glb_parse: {e}" for e in errs)
                except Exception as k_exc:
                    problems.append(f"glb_parse: {str(k_exc).splitlines()[-1][:100]}")
            else:
                s3d.export(obj, str(glb_p))

            if want_joints and exported_joints != want_joints:
                problems.append(f"joints {exported_joints} != required {want_joints}")

            results.append({
                "exec_ok": True,
                "dims_mm": spans,
                "joints": exported_joints,
                "part_count": part_count,
                "tri_count": tri_count,
                "fill_ratio": fill_ratio,
                "problems": problems,
            })
        except Exception as exc:
            results.append({"exec_ok": False, "problems": [str(exc).splitlines()[-1][:140]]})
        finally:
            if HAS_ALARM:
                signal.alarm(0)
            glb_p.unlink(missing_ok=True)
            prog_p.unlink(missing_ok=True)

out_json.write_text(json.dumps(results), encoding="utf-8")
"""


def extract_python_code(text: str) -> str:
    # Strip any <think>...</think> prefix if emitted
    cleaned = re.sub(r"<think>[\s\S]*?</think>", "", text).strip()
    m = CODE_FENCE_RE.search(cleaned)
    if m:
        return m.group(1).strip() + "\n"
    if "import sand3d" in cleaned and "def build" in cleaned:
        idx = cleaned.find("import ")
        return cleaned[idx:].strip() + "\n"
    return cleaned + "\n"


def load_model_and_trim_vram(base_repo: str, use_qlora: bool):
    load_kwargs: dict[str, Any] = {
        "trust_remote_code": True,
        "attn_implementation": "sdpa",
        "low_cpu_mem_usage": True,
    }
    if use_qlora:
        load_kwargs["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.bfloat16,
            bnb_4bit_use_double_quant=True,
        )
        load_kwargs["device_map"] = "auto"
    else:
        load_kwargs["dtype"] = torch.bfloat16
        if torch.cuda.is_available():
            load_kwargs["device_map"] = {"": 0}

    try:
        model = AutoModelForCausalLM.from_pretrained(base_repo, **load_kwargs)
    except ValueError:
        from transformers import AutoModelForImageTextToText

        model = AutoModelForImageTextToText.from_pretrained(base_repo, **load_kwargs)

    model.config.use_cache = False

    # Free VRAM from unused multimodal ViT tower and MTP module during pure text-to-CAD SFT/RLVR
    inner = getattr(model, "model", model)
    for attr in ("visual", "vision_tower"):
        if hasattr(inner, attr) and getattr(inner, attr) is not None:
            try:
                getattr(inner, attr).to("cpu")
            except Exception:
                pass
    if hasattr(model, "mtp") and getattr(model, "mtp") is not None:
        try:
            model.mtp.to("cpu")
        except Exception:
            pass
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    if use_qlora:
        model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True)
    return model


def download_reward_bundle(data_repo: str) -> tuple[Path, Any]:
    bundle_dir = Path("/tmp/v6_reward_bundle")
    bundle_dir.mkdir(parents=True, exist_ok=True)
    for fname in ("grpo_reward_v6.py", "export_khr.py", "verify_kit.py"):
        try:
            p = hf_hub_download(repo_id=data_repo, filename=f"bundle/{fname}", repo_type="dataset")
            (bundle_dir / fname).write_text(Path(p).read_text(encoding="utf-8"), encoding="utf-8")
        except Exception as exc:
            print(f"[v6] optional bundle/{fname} unavailable ({exc}); using standalone fallback", flush=True)

    grpo_mod = None
    if (bundle_dir / "grpo_reward_v6.py").is_file():
        sys.path.insert(0, str(bundle_dir))
        import grpo_reward_v6 as _grpo_mod

        grpo_mod = _grpo_mod
    return bundle_dir, grpo_mod


def encode_chat_ids(tok: Any, messages: list[dict[str, str]], add_generation_prompt: bool) -> list[int]:
    try:
        ids = tok.apply_chat_template(
            messages,
            tokenize=True,
            add_generation_prompt=add_generation_prompt,
            enable_thinking=False,
        )
    except TypeError:
        ids = tok.apply_chat_template(
            messages,
            tokenize=True,
            add_generation_prompt=add_generation_prompt,
        )
    if hasattr(ids, "input_ids"):
        ids = ids["input_ids"]
    elif isinstance(ids, dict) and "input_ids" in ids:
        ids = ids["input_ids"]
    if ids and isinstance(ids[0], list):
        ids = ids[0]
    return [int(x) for x in ids]


def build_lora_config(stage: str, include_experts: bool) -> LoraConfig:
    preset = STAGE_DEFAULTS[stage]
    cfg_kwargs: dict[str, Any] = {
        "r": 16 if include_experts else preset["lora_r"],
        "lora_alpha": 32 if include_experts else preset["lora_alpha"],
        # peft.tuners.lora.layer.ParamWrapper strictly requires lora_dropout == 0.0
        "lora_dropout": 0.0 if include_experts else 0.05,
        "bias": "none",
        "task_type": "CAUSAL_LM",
        "target_modules": [
            "q_proj",
            "k_proj",
            "v_proj",
            "o_proj",
            "in_proj_qkv",
            "in_proj_z",
            "out_proj",
            "gate_proj",
            "up_proj",
            "down_proj",
        ],
        "exclude_modules": r".*(visual|vision_tower|mtp|indexer|hyper_connection|\bgate\b|shared_expert_gate).*",
    }
    if include_experts and stage == "b":
        cfg_kwargs["target_parameters"] = [
            "mlp.experts.gate_up_proj",
            "mlp.experts.down_proj",
        ]
    return LoraConfig(**cfg_kwargs)


def format_grpo_example(tok: Any, r: dict[str, Any]) -> dict[str, Any]:
    dims = r.get("dims_mm")
    joints = r.get("joints") or []
    tb = r.get("tri_budget")
    lines = [f"Piece ID: `{r['id']}`"]
    if dims:
        lines.append(f"Target sorted bounding box (mm): {[round(float(x), 1) for x in dims]}")
    if joints:
        lines.append(f"Required `s3d.joint` names: {joints}")
    if tb:
        lines.append(f"Triangle budget: <= {int(tb)} triangles")
    lines.append(f"Specification: {r['prompt']}")
    u_txt = "\n".join(lines)
    msgs = [
        {"role": "system", "content": LORA_SFT_SYSTEM},
        {"role": "user", "content": u_txt},
    ]
    try:
        p_str = tok.apply_chat_template(
            msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False
        )
    except TypeError:
        p_str = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    return {
        "prompt": p_str,
        "raw_prompt_text": r["prompt"],
        "dims_mm": dims,
        "joints": joints,
        "tri_budget": tb,
        "ref_part_count": r.get("ref_part_count"),
        "ref_tris": r.get("ref_tris"),
        "ref_fill_ratio": r.get("ref_fill_ratio"),
    }


def make_rlvr_reward_fn(bundle_dir: Path, grpo_mod: Any, python_exe: str | None = None):
    py_bin = python_exe or sys.executable

    def sand3d_rlvr_reward(completions: list[Any], **kwargs: Any) -> list[float]:
        codes: list[str] = []
        for comp in completions:
            if isinstance(comp, list) and comp and isinstance(comp[-1], dict):
                txt = comp[-1].get("content", "")
            elif isinstance(comp, dict):
                txt = comp.get("content", "")
            else:
                txt = str(comp)
            codes.append(extract_python_code(txt))

        dims_list = kwargs.get("dims_mm") or [None] * len(codes)
        joints_list = kwargs.get("joints") or [[] for _ in codes]
        tri_budgets = kwargs.get("tri_budget") or [None] * len(codes)
        ref_parts = kwargs.get("ref_part_count") or [None] * len(codes)
        ref_tris = kwargs.get("ref_tris") or [None] * len(codes)
        ref_fills = kwargs.get("ref_fill_ratio") or [None] * len(codes)
        raw_prompts = kwargs.get("raw_prompt_text") or ["" for _ in codes]

        batch_payload = [
            {"code": c, "dims_mm": dims_list[i], "joints": joints_list[i]}
            for i, c in enumerate(codes)
        ]

        metrics_list: list[dict[str, Any]] = [{"exec_ok": False, "problems": ["timeout"]} for _ in codes]
        with tempfile.TemporaryDirectory() as td_s:
            td = Path(td_s)
            in_p = td / "in.json"
            out_p = td / "out.json"
            in_p.write_text(json.dumps(batch_payload), encoding="utf-8")
            try:
                proc = subprocess.run(
                    [py_bin, "-c", _BPY_REWARD_SUBPROCESS, str(bundle_dir), str(in_p), str(out_p)],
                    capture_output=True,
                    text=True,
                    timeout=max(25.0, 6.0 * len(codes)),
                )
                if proc.returncode == 0 and out_p.is_file():
                    metrics_list = json.loads(out_p.read_text(encoding="utf-8"))
                else:
                    err_tail = (proc.stderr or proc.stdout or "").strip()[-350:]
                    print(f"[v6-rlvr] subprocess rc={proc.returncode} err={err_tail!r}", flush=True)
            except subprocess.TimeoutExpired:
                print("[v6-rlvr] subprocess batch timeout expired", flush=True)

        rewards: list[float] = []
        for i, m in enumerate(metrics_list):
            spec = {
                "prompt": raw_prompts[i],
                "dims_mm": dims_list[i],
                "joints": joints_list[i],
                "tri_budget": tri_budgets[i],
                "ref_part_count": ref_parts[i],
                "ref_tris": ref_tris[i],
                "ref_fill_ratio": ref_fills[i],
            }
            if grpo_mod is not None:
                scored = grpo_mod.score_metrics_bundle(m, spec, codes[i])
                rewards.append(float(scored["reward"]))
            else:
                if not m.get("exec_ok"):
                    rewards.append(0.0)
                else:
                    pen = 0.20 * len(m.get("problems") or [])
                    two_box = -0.15 if (spec["joints"] and int(m.get("part_count", 0)) <= 2) else 0.0
                    rewards.append(max(0.0, min(1.0, round(1.0 - pen + two_box, 4))))
        if all(r == 0.0 for r in rewards) and metrics_list:
            p0 = metrics_list[0].get("problems") or []
            c0 = (codes[0] or "").strip().splitlines()[:3]
            print(f"[v6-rlvr] rollout rewards={rewards} (sample0_problems={p0[:2]}, sample0_head={c0})", flush=True)
        else:
            print(f"[v6-rlvr] rollout rewards={rewards}", flush=True)
        return rewards

    return sand3d_rlvr_reward


def ensure_bpy_reward_preflight(bundle_dir: Path, grpo_mod: Any) -> None:
    """Verify headless bpy + sand3d reward subprocess works in <5s BEFORE loading 111 GB weights."""
    probe_code = (
        "```python\nimport sand3d as s3d\n"
        "def build():\n"
        "    a = s3d.at(s3d.material(s3d.box('pedestal', 120, 120, 50), 'oak', '#8B5A2B'), z=0)\n"
        "    b = s3d.at(s3d.material(s3d.box('shaft', 80, 80, 50), 'oak', '#8B5A2B'), z=50)\n"
        "    c = s3d.at(s3d.material(s3d.box('cap', 100, 100, 50), 'brass', '#D4A843'), z=100)\n"
        "    return s3d.assembly('probe_pillar', a, b, c)\n```\n"
    )
    fn = make_rlvr_reward_fn(bundle_dir, grpo_mod)
    r = fn([probe_code], dims_mm=[[120.0, 120.0, 150.0]], joints=[[]], raw_prompt_text=["Three-tier oak and brass pillar."])
    if r and r[0] > 0.5:
        print(f"[v6-preflight] Headless bpy + sand3d reward preflight OK (score={r[0]})", flush=True)
        return

    if sys.platform.startswith("linux") and os.geteuid() == 0:
        print("[v6-preflight] Installing Debian X11/GL shared libraries required by headless bpy...", flush=True)
        subprocess.run(["apt-get", "update", "-qq"], check=False)
        subprocess.run(
            [
                "apt-get",
                "install",
                "-y",
                "-qq",
                "--no-install-recommends",
                "libx11-6",
                "libxi6",
                "libxxf86vm1",
                "libxfixes3",
                "libxrender1",
                "libgl1",
                "libxkbcommon0",
                "libsm6",
                "libice6",
                "libgomp1",
            ],
            check=True,
        )
        r2 = fn([probe_code], dims_mm=[[120.0, 120.0, 150.0]], joints=[[]], raw_prompt_text=["Three-tier oak and brass pillar."])
        if r2 and r2[0] > 0.5:
            print(f"[v6-preflight] Headless bpy + sand3d reward preflight OK after apt-get (score={r2[0]})", flush=True)
            return
    raise RuntimeError(f"Headless bpy reward preflight failed (scores={r}); aborting before loading GPU weights!")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--stage", choices=("a", "b"), default=os.environ.get("STAGE", "a"))
    ap.add_argument("--data", default=os.environ.get("DATA", "pifreak/cubicwave-sand3d-v6"))
    ap.add_argument("--base", default=os.environ.get("BASE", ""))
    ap.add_argument("--out", default=os.environ.get("OUT", ""))
    ap.add_argument("--public-model", default=os.environ.get("PUBLIC_MODEL", ""))
    ap.add_argument("--smoke", action="store_true", default=os.environ.get("SMOKE") == "1")
    ap.add_argument("--qlora", action="store_true", default=os.environ.get("QLORA") == "1")
    ap.add_argument("--sft-only", action="store_true")
    ap.add_argument("--grpo-only", action="store_true")
    ap.add_argument("--preflight-only", action="store_true")
    ap.add_argument("--resume-lora", default="")
    ap.add_argument("--adapt-experts", action="store_true", help="Also adapt 3D MoE expert parameters (mlp.experts.gate_up_proj/down_proj) during SFT, then merge before Dr.GRPO")
    ap.add_argument("--merge-bf16", action="store_true")
    ap.add_argument("--s1-epochs", type=float, default=1.5)
    ap.add_argument("--s2-epochs", type=float, default=2.5)
    ap.add_argument("--grpo-steps", type=int, default=0)
    args = ap.parse_args()

    preset = STAGE_DEFAULTS[args.stage]
    canonical_base = preset["base"]
    base_repo = args.base or canonical_base
    out_repo = args.out or preset["out"]
    pub_repo = args.public_model or preset["public_model"]
    grpo_steps = 2 if args.smoke else (args.grpo_steps or preset["grpo_steps"])

    api = HfApi()
    try:
        base_sha = api.model_info(canonical_base).sha
    except Exception:
        base_sha = "unknown"

    def _fix_adapter_base_path(adapter_dir: str) -> None:
        cfg_p = Path(adapter_dir) / "adapter_config.json"
        if cfg_p.is_file():
            data = json.loads(cfg_p.read_text(encoding="utf-8"))
            if data.get("base_model_name_or_path") != canonical_base:
                data["base_model_name_or_path"] = canonical_base
                cfg_p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        rm_p = Path(adapter_dir) / "README.md"
        rm_p.write_text(
            f"---\nlibrary_name: peft\nlicense: apache-2.0\nbase_model: {canonical_base}\n---\n\n"
            f"# Sand3D-KHR v6 LoRA Adapter (`{canonical_base}` @ `{base_sha[:10]}`)\n",
            encoding="utf-8",
        )

    print(
        json.dumps(
            {
                "stage": args.stage,
                "base": base_repo,
                "canonical_base": canonical_base,
                "base_sha": base_sha,
                "data": args.data,
                "out": out_repo,
                "smoke": args.smoke,
                "qlora": args.qlora,
                "grpo_steps": grpo_steps,
                "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu",
                "vram_gb": round(torch.cuda.get_device_properties(0).total_memory / 1e9, 1)
                if torch.cuda.is_available()
                else 0,
            }
        ),
        flush=True,
    )

    bundle_dir = None
    grpo_mod = None
    if not args.sft_only or args.preflight_only:
        bundle_dir, grpo_mod = download_reward_bundle(args.data)
        ensure_bpy_reward_preflight(bundle_dir, grpo_mod)
        if args.preflight_only:
            print("[v6-preflight] PREFLIGHT-ONLY COMPLETE!", flush=True)
            return 0

    tok = AutoTokenizer.from_pretrained(base_repo, trust_remote_code=True)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token

    s1_ds = s2_train_ds = s2_valid_ds = None
    if not args.grpo_only:
        ds = load_dataset(
            args.data,
            data_files={
                "s1": "data/stage1_train.jsonl",
                "s2_train": "data/stage2_train.jsonl",
                "s2_valid": "data/stage2_valid.jsonl",
            },
        )

        def _to_pretokenized(max_len: int):
            def _fn(row: dict[str, Any]) -> dict[str, Any]:
                m = row["messages"]
                p_ids = encode_chat_ids(tok, m[:-1], add_generation_prompt=True)
                full_ids = encode_chat_ids(tok, m, add_generation_prompt=False)
                if len(full_ids) > max_len:
                    full_ids = full_ids[:max_len]
                plen = min(len(p_ids), len(full_ids))
                mask = [0] * plen + [1] * (len(full_ids) - plen)
                return {"input_ids": full_ids, "completion_mask": mask}
            return _fn

        s1_ds = ds["s1"].map(_to_pretokenized(4096), remove_columns=["messages"])
        s2_train_ds = ds["s2_train"].map(_to_pretokenized(5120), remove_columns=["messages"])
        s2_valid_ds = ds["s2_valid"].map(_to_pretokenized(5120), remove_columns=["messages"])
        print(
            json.dumps(
                {
                    "s1_rows": len(s1_ds),
                    "s2_train_rows": len(s2_train_ds),
                    "s2_valid_rows": len(s2_valid_ds),
                    "sample_s1_len": len(s1_ds[0]["input_ids"]),
                    "sample_s1_comp_tokens": sum(s1_ds[0]["completion_mask"]),
                }
            ),
            flush=True,
        )

    model = load_model_and_trim_vram(base_repo, use_qlora=args.qlora)
    model.config._name_or_path = canonical_base
    if hasattr(model, "name_or_path"):
        try:
            model.name_or_path = canonical_base
        except Exception:
            pass

    if args.resume_lora:
        need_merge_before_grpo = bool(args.adapt_experts and args.stage == "b" and args.grpo_only and not args.qlora)
        model = PeftModel.from_pretrained(model, args.resume_lora, is_trainable=not need_merge_before_grpo)
    else:
        model = get_peft_model(
            model, build_lora_config(stage=args.stage, include_experts=args.adapt_experts and not args.grpo_only)
        )
    model.print_trainable_parameters()

    api = HfApi()
    metrics: dict[str, Any] = {}

    if not args.grpo_only:
        print("[v6] === STAGE 1: Compiler-Verified Sandflow Grammar Lock-In ===", flush=True)
        s1_cfg = SFTConfig(
            output_dir="/tmp/v6_stage1",
            max_length=4096,
            num_train_epochs=args.s1_epochs,
            max_steps=4 if args.smoke else -1,
            per_device_train_batch_size=preset["s1_bs"],
            gradient_accumulation_steps=preset["s1_ga"],
            learning_rate=preset["s1_lr"],
            lr_scheduler_type="cosine",
            warmup_steps=2 if args.smoke else 20,
            optim="paged_adamw_8bit",
            bf16=True,
            activation_checkpointing=True,
            logging_steps=2 if args.smoke else 15,
            eval_strategy="no",
            save_strategy="no",
            report_to="none",
            completion_only_loss=True,
        )
        s1_trainer = SFTTrainer(model=model, args=s1_cfg, train_dataset=s1_ds, processing_class=tok)
        s1_trainer.train()
        model = s1_trainer.model
        del s1_trainer
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

        print("[v6] === STAGE 2: Multi-Teacher CubicWave + Metropolis KHR + Repair ===", flush=True)
        if not args.smoke:
            api.create_repo(out_repo + "-sft-lora", private=True, exist_ok=True)
        s2_cfg = SFTConfig(
            output_dir="/tmp/v6_stage2",
            max_length=5120,
            num_train_epochs=args.s2_epochs,
            max_steps=4 if args.smoke else -1,
            per_device_train_batch_size=preset["s2_bs"],
            gradient_accumulation_steps=preset["s2_ga"],
            learning_rate=preset["s2_lr"],
            lr_scheduler_type="cosine",
            warmup_steps=2 if args.smoke else 25,
            optim="paged_adamw_8bit",
            bf16=True,
            activation_checkpointing=True,
            logging_steps=2 if args.smoke else 15,
            eval_strategy="steps",
            eval_steps=4 if args.smoke else 200,
            save_strategy="steps",
            save_steps=4 if args.smoke else 200,
            save_total_limit=2,
            load_best_model_at_end=not args.smoke,
            metric_for_best_model="eval_loss",
            greater_is_better=False,
            push_to_hub=not args.smoke,
            hub_model_id=(out_repo + "-sft-lora") if not args.smoke else None,
            hub_strategy="every_save",
            hub_private_repo=True,
            report_to="none",
            completion_only_loss=True,
        )
        s2_trainer = SFTTrainer(
            model=model,
            args=s2_cfg,
            train_dataset=s2_train_ds,
            eval_dataset=s2_valid_ds.select(range(min(16, len(s2_valid_ds)))) if args.smoke else s2_valid_ds,
            processing_class=tok,
        )
        s2_trainer.train()
        metrics = s2_trainer.evaluate()
        model = s2_trainer.model
        del s2_trainer
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        print("[v6] SFT eval metrics:", json.dumps(metrics), flush=True)

        if not args.smoke:
            Path("/tmp/v6_sft_lora").mkdir(parents=True, exist_ok=True)
            model.save_pretrained("/tmp/v6_sft_lora")
            _fix_adapter_base_path("/tmp/v6_sft_lora")
            tok.save_pretrained("/tmp/v6_sft_lora")
            api.create_repo(out_repo + "-sft-lora", private=True, exist_ok=True)
            api.upload_folder(
                repo_id=out_repo + "-sft-lora",
                folder_path="/tmp/v6_sft_lora",
                commit_message=f"v6 SFT LoRA on {canonical_base}@{base_sha[:10]} (eval_loss={metrics.get('eval_loss', 0.0):.4f})",
            )
            print("[v6] PUSHED SFT LORA CHECKPOINT:", out_repo + "-sft-lora", flush=True)

    if not args.sft_only:
        # Per HF PEFT MoE docs: unmerged 3D `target_parameters` LoRA materializes all 256 experts on
        # autoregressive decode. Merging the SFT expert adapters into BF16 before attaching a lightweight
        # RLVR LoRA keeps full 256-expert SFT adaptation with zero decode slowdown during Dr.GRPO!
        if args.adapt_experts and args.stage == "b" and (not args.grpo_only or bool(args.resume_lora)) and not args.qlora:
            print("[v6] Merging 256-expert SFT LoRA into BF16 base before Stage-3 Dr.GRPO rollouts...", flush=True)
            model = model.merge_and_unload()
            gc.collect()
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
            model = get_peft_model(model, build_lora_config(stage=args.stage, include_experts=False))
            model.print_trainable_parameters()

        print("[v6] === STAGE 3: Anti-Reward-Hacking Dr.GRPO RLVR (Headless bpy + sand3d 1.7.0) ===", flush=True)
        if bundle_dir is None:
            bundle_dir, grpo_mod = download_reward_bundle(args.data)
            ensure_bpy_reward_preflight(bundle_dir, grpo_mod)
        grpo_raw = load_dataset(args.data, data_files={"grpo": "data/grpo_prompts_v6.jsonl"})["grpo"]
        if args.smoke:
            grpo_raw = grpo_raw.select(range(min(8, len(grpo_raw))))

        grpo_ds = grpo_raw.map(lambda r: format_grpo_example(tok, r))
        reward_fn = make_rlvr_reward_fn(bundle_dir, grpo_mod)

        # Re-enable KV cache for autoregressive Dr.GRPO rollout generation!
        # TRL's `_unwrap_model_for_generation` toggles activation_checkpointing off during `.generate()`,
        # and does NOT flip `model.config.use_cache` back to True if it was set to False for SFT.
        model.config.use_cache = True
        if hasattr(model, "generation_config") and model.generation_config is not None:
            model.generation_config.use_cache = True

        if not args.smoke:
            api.create_repo(out_repo + "-lora", private=True, exist_ok=True)

        grpo_cfg = GRPOConfig(
            output_dir="/tmp/v6_grpo",
            loss_type="dr_grpo",
            scale_rewards="none",
            mask_truncated_completions=True,
            max_steps=grpo_steps,
            per_device_train_batch_size=1,
            gradient_accumulation_steps=4,
            num_generations=4,
            max_completion_length=1536,
            temperature=0.7,
            top_p=0.80,
            top_k=20,
            repetition_penalty=1.05,
            generation_kwargs={"use_cache": True},
            learning_rate=preset["grpo_lr"],
            lr_scheduler_type="cosine",
            warmup_steps=1 if args.smoke else 8,
            beta=0.02,
            optim="paged_adamw_8bit",
            bf16=True,
            activation_checkpointing=True,
            logging_steps=1 if args.smoke else 5,
            save_strategy="no" if args.smoke else "steps",
            save_steps=25,
            push_to_hub=not args.smoke,
            hub_model_id=(out_repo + "-lora") if not args.smoke else None,
            hub_strategy="every_save",
            hub_private_repo=True,
            report_to="none",
        )
        grpo_trainer = GRPOTrainer(
            model=model,
            reward_funcs=[reward_fn],
            args=grpo_cfg,
            train_dataset=grpo_ds,
            processing_class=tok,
        )
        grpo_trainer.train()
        model = grpo_trainer.model

    if args.smoke:
        if torch.cuda.is_available():
            peak_gb = round(torch.cuda.max_memory_allocated(0) / 1e9, 2)
            print(f"[v6] SMOKE OK! Peak CUDA memory allocated: {peak_gb} GB", flush=True)
        else:
            print("[v6] SMOKE OK!", flush=True)
        return 0

    # Push final v6 LoRA (SFT + Dr.GRPO)
    Path("/tmp/v6_final_lora").mkdir(parents=True, exist_ok=True)
    model.save_pretrained("/tmp/v6_final_lora")
    _fix_adapter_base_path("/tmp/v6_final_lora")
    tok.save_pretrained("/tmp/v6_final_lora")
    api.create_repo(out_repo + "-lora", private=True, exist_ok=True)
    api.upload_folder(
        repo_id=out_repo + "-lora",
        folder_path="/tmp/v6_final_lora",
        commit_message=f"v6 Final SFT + Dr.GRPO LoRA on {canonical_base}@{base_sha[:10]}",
    )
    print("[v6] PUSHED FINAL LORA:", out_repo + "-lora", flush=True)

    do_merge = args.merge_bf16 or (preset["export_merged_bf16"] and not args.qlora)
    if do_merge:
        print("[v6] Merging BF16 weights...", flush=True)
        merged = model.merge_and_unload()
        Path("/tmp/v6_merged").mkdir(parents=True, exist_ok=True)
        merged.save_pretrained("/tmp/v6_merged", safe_serialization=True)
        tok.save_pretrained("/tmp/v6_merged")

        card = (
            f"---\nlibrary_name: transformers\nlicense: apache-2.0\nbase_model: {canonical_base}\n"
            "tags:\n  - sand3d\n  - cad\n  - gltf\n  - khronos\n  - dr-grpo\n---\n\n"
            f"# {pub_repo.split('/')[-1]} (v6 SFT + Dr.GRPO)\n\n"
            f"Multi-teacher compiler-verified 2-stage LoRA + 5-stage anti-reward-hacking `Dr.GRPO` fine-tune of `{canonical_base}` "
            "for deterministic `sand3d` 1.7.0 procedural CAD -> Khronos-valid KHR physics `.glb` generation.\n\n"
            f"## Affirmative System Prompt\n```text\n{LORA_SFT_SYSTEM}\n```\n"
        )
        assert _BANNED.search(card) is None, "Model card violated positive-prose contract!"
        Path("/tmp/v6_merged/README.md").write_text(card, encoding="utf-8")

        api.create_repo(pub_repo, private=False, exist_ok=True)
        api.upload_folder(repo_id=pub_repo, folder_path="/tmp/v6_merged", commit_message=f"v6 merged bf16 ({base_repo})")
        print("[v6] PUSHED PUBLIC MERGED:", pub_repo, flush=True)

        if preset["export_gguf"]:
            try:
                Path("/tmp/v6_gguf").mkdir(parents=True, exist_ok=True)
                subprocess.run(
                    ["git", "clone", "--depth", "1", "https://github.com/ggml-org/llama.cpp.git", "/tmp/llama.cpp"],
                    check=True,
                )
                gguf_name = f"{pub_repo.split('/')[-1].lower()}-v6-q8_0.gguf"
                gguf_path = f"/tmp/v6_gguf/{gguf_name}"
                subprocess.run(
                    ["python", "/tmp/llama.cpp/convert_hf_to_gguf.py", "/tmp/v6_merged", "--outfile", gguf_path, "--outtype", "q8_0"],
                    check=True,
                )
                api.upload_folder(
                    repo_id=pub_repo,
                    folder_path="/tmp/v6_gguf",
                    path_in_repo="gguf",
                    commit_message=f"v6 Q8_0 GGUF ({gguf_name})",
                )
                print("[v6] PUSHED GGUF:", f"{pub_repo}/gguf/{gguf_name}", flush=True)
            except Exception as g_exc:
                print(f"[v6] GGUF conversion skipped ({g_exc}); BF16 + LoRA repos are safely uploaded.", flush=True)

    print("[v6] ALL STAGES COMPLETE!", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
