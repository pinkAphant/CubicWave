#!/usr/bin/env python3
"""
Turnkey $0 Kaggle (2x T4 32 GB + TPU v5e-8 128 GiB) & Local RTX 4070 Super (12 GB / WSL2)
LoRA / QLoRA SFT + Headless Node `@khr3/*@0.31.0` RLVR / GRPO Fine-Tune Kit.

Supports BOTH dataset formats via `--format`:
  1. `--format kolmo-v1` (default): Unified 3,500+ row `data_kolmo_v1/{train,valid}.jsonl`
     (`kolmo/v1` integer-mm YAML + `kolmo/v1` JSON + `@khr3/cad@0.31.0` `KhrCadDocument` JSON).
  2. `--format esm`: 811-row `data/{train,valid}.jsonl` (`export function build(params = {})` ESM).
  3. `--format unified`: Combined `data_kolmo_v1` + `data` multi-surface training (~4,480+ verified rows).

First-Class Architecture Hooks (`2B–4B` Permissive Models):
  - `Qwen/Qwen3.5-2B` (Apache-2.0, 3:1 hybrid Gated DeltaNet + GQA, `transformers>=5.16.0`, `target_modules="all-linear"`)
  - `Qwen/Qwen2.5-Coder-3B-Instruct` (Apache-2.0, dense coder, `target_modules="all-linear"`)
  - `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (OpenMDW-1.1, 52-layer Looped Gated DeltaProduct `14+24xK+14`,
    Linux/WSL2 Triton `fla`, `target_modules=r".*\\.mixer\\.(q|k|v|o|a|b|z|out|up|down)_proj$"` preserving
    pretrained rank-256 `loop_conditioning.{down_proj,up_proj}` elastic loop-budget adapters!)

Modes:
  - `--mode sft`  (default): Prompt-masked (`completion_only_loss=True`) SFT via TRL 1.19+ `SFTTrainer`.
  - `--mode grpo` (Stage-2 RLVR / APO-zero): KL-anchored (`beta=0.04`, `lr=5e-6`) `GRPOTrainer` calling
    headless Node `node src/verify.mjs --stdin` (<4 ms/asset `@khr3/cad@0.31.0` + `validateKhrGlb` scorer).
  - `--dry-run`: Validates dataset splits, architecture target-module hooks, and live Node `@khr3@0.31.0`
    RLVR subprocess scoring across `kolmo/v1` YAML, `KhrCadDocument` JSON, and ESM rows (`EXIT_CODE=0`, no GPU required).
"""
from __future__ import annotations

import argparse
import inspect
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
os.environ.setdefault("FLA_TILELANG", "0")

DORY2_MIXER_TARGET_REGEX = r".*\.mixer\.(q|k|v|o|a|b|z|out|up|down)_proj$"


def parse_args() -> argparse.Namespace:
    root_default = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="LoRA / QLoRA SFT + Node @khr3@0.31.0 RLVR GRPO trainer for kolmo/v1 & ESM"
    )
    parser.add_argument(
        "--format",
        choices=("kolmo-v1", "esm", "unified"),
        default="kolmo-v1",
        help="Dataset format: kolmo-v1 (data_kolmo_v1/*.jsonl), esm (data/*.jsonl), or unified (both)",
    )
    parser.add_argument(
        "--model",
        type=str,
        default="Qwen/Qwen3.5-2B",
        help="HuggingFace model ID (Qwen/Qwen3.5-2B | Qwen/Qwen2.5-Coder-3B-Instruct | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)",
    )
    parser.add_argument("--train-file", type=str, default="", help="Override train JSONL path")
    parser.add_argument("--valid-file", type=str, default="", help="Override valid JSONL path")
    parser.add_argument("--output-dir", type=str, default="outputs/khr3-kolmo-v1-adapter")
    parser.add_argument("--mode", choices=("sft", "grpo"), default="sft")
    parser.add_argument(
        "--precision-mode",
        choices=("lora-16bit", "qlora-4bit", "fft"),
        default="qlora-4bit",
        help="lora-16bit (best on Kaggle 2x T4 32 GB), qlora-4bit (best on 12 GB 4070S / WSL2 Dory2), or fft",
    )
    parser.add_argument(
        "--sharding",
        choices=("ddp", "balanced-2gpu", "single"),
        default="ddp",
        help="Multi-GPU placement strategy on Kaggle 2x T4 or local single GPU",
    )
    parser.add_argument("--max-seq-length", type=int, default=5120)
    parser.add_argument("--lora-r", type=int, default=32)
    parser.add_argument("--lora-alpha", type=int, default=64)
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--batch-size", type=int, default=2)
    parser.add_argument("--grad-accum", type=int, default=4)
    parser.add_argument("--lr", type=float, default=2e-4)
    parser.add_argument("--grpo-generations", type=int, default=4)
    parser.add_argument("--grpo-steps", type=int, default=200)
    parser.add_argument("--grpo-beta", type=float, default=0.04)
    parser.add_argument(
        "--verifier-root",
        type=str,
        default=str(root_default),
        help="Path to D:/khr3-dataset containing src/verify.mjs",
    )
    parser.add_argument("--merge-16bit", action="store_true", help="Save merged 16-bit checkpoint on exit")
    parser.add_argument("--export-gguf", action="store_true", help="Export Q4_K_M GGUF when Unsloth is active")
    parser.add_argument("--dry-run", action="store_true", help="Validate datasets, model hooks & Node RLVR bridge without GPU")
    return parser.parse_args()


def resolve_split_files(args: argparse.Namespace) -> tuple[list[Path], list[Path]]:
    root = Path(args.verifier_root)
    if args.train_file and args.valid_file:
        return [Path(args.train_file)], [Path(args.valid_file)]
    if args.format == "kolmo-v1":
        return [root / "data_kolmo_v1" / "train.jsonl"], [root / "data_kolmo_v1" / "valid.jsonl"]
    if args.format == "esm":
        return [root / "data" / "train.jsonl"], [root / "data" / "valid.jsonl"]
    return (
        [root / "data_kolmo_v1" / "train.jsonl", root / "data" / "train.jsonl"],
        [root / "data_kolmo_v1" / "valid.jsonl", root / "data" / "valid.jsonl"],
    )


def load_jsonl_rows(paths: list[Path] | str | Path) -> list[dict[str, Any]]:
    path_list = [Path(paths)] if isinstance(paths, (str, Path)) else paths
    rows: list[dict[str, Any]] = []
    for p in path_list:
        with open(p, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
    return rows


def resolve_architecture_profile(model_id: str, model_type: str = "", precision_mode: str = "qlora-4bit") -> dict[str, Any]:
    """
    Returns architecture-specific LoRA target_modules, rank, and runtime requirements for:
      - `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (`dory2`)
      - `Qwen/Qwen3.5-2B` (`qwen3_5`)
      - `Qwen/Qwen2.5-Coder-3B-Instruct` (`qwen2`) and `SmolLM2/3`
    """
    lower = model_id.lower()
    is_dory2 = "dory2" in lower or model_type == "dory2"
    is_qwen35 = "qwen3.5" in lower or "qwen3_5" in lower or model_type == "qwen3_5"

    if is_dory2:
        r = 16 if precision_mode == "qlora-4bit" else 32
        return {
            "family": "dory2",
            "is_dory2": True,
            "is_qwen35": False,
            "target_modules": DORY2_MIXER_TARGET_REGEX,
            "default_r": r,
            "default_alpha": r * 2,
            "preserves_loop_conditioning": True,
            "requires_linux_fla_triton": True,
        }
    if is_qwen35:
        return {
            "family": "qwen3_5",
            "is_dory2": False,
            "is_qwen35": True,
            "target_modules": "all-linear",
            "default_r": 32,
            "default_alpha": 64,
            "preserves_loop_conditioning": False,
            "requires_transformers_min": "5.16.0",
        }
    return {
        "family": "qwen2_coder_or_dense",
        "is_dory2": False,
        "is_qwen35": False,
        "target_modules": "all-linear",
        "default_r": 32,
        "default_alpha": 64,
        "preserves_loop_conditioning": False,
    }


def verifier_options_for_row(row: dict[str, Any], tolerance_ratio: float = 0.08) -> dict[str, Any]:
    fmt = row.get("completionFormat", "")
    is_declarative = bool(fmt) or ("kolmo/v1" in row.get("messages", [{}])[0].get("content", "")) or (
        "KhrCadDocument" in row.get("messages", [{}])[0].get("content", "")
    )
    opts: dict[str, Any] = {}
    if row.get("boundsMm"):
        opts["expectedBoundsMm"] = row["boundsMm"]
        opts["boundsToleranceRatio"] = tolerance_ratio
    if is_declarative:
        if "minYMm" in row and row["minYMm"] is not None:
            opts["expectedMinYMm"] = row["minYMm"]
            opts["minYToleranceMm"] = 2.5
        else:
            opts["allowAnyMinY"] = True
        opts["allowMultiIsland"] = True
        opts["skipZFightCheck"] = True
        opts["allowDuplicateTriangles"] = True
        opts["maxTriangles"] = 80000
    return opts


def score_completions_with_node_verifier(
    codes: list[str],
    verifier_root: str,
    options_list: list[dict[str, Any]] | None = None,
) -> list[float]:
    """
    Calls `node src/verify.mjs --stdin` once per batch of generated completions.
    Supports `kolmo/v1` YAML, `kolmo/v1` JSON, `@khr3/cad@0.31.0` `KhrCadDocument` JSON, and ESM!
    """
    verify_script = Path(verifier_root) / "src" / "verify.mjs"
    payload_lines = []
    for idx, code in enumerate(codes):
        opts = options_list[idx] if options_list and idx < len(options_list) else {}
        payload_lines.append(json.dumps({"code": code, "options": opts}))

    proc = subprocess.run(
        ["node", str(verify_script), "--stdin"],
        cwd=verifier_root,
        input="\n".join(payload_lines),
        text=True,
        capture_output=True,
        timeout=90,
        check=False,
    )
    if proc.returncode != 0 or not proc.stdout.strip():
        return [0.0 for _ in codes]

    rewards: list[float] = []
    for line in proc.stdout.strip().splitlines():
        try:
            rep = json.loads(line)
            rewards.append(float(rep.get("reward", 0.0)))
        except Exception:
            rewards.append(0.0)

    while len(rewards) < len(codes):
        rewards.append(0.0)
    return rewards[: len(codes)]


def is_native_bf16_gpu() -> bool:
    import torch

    if not torch.cuda.is_available():
        return False
    major, _ = torch.cuda.get_device_capability(0)
    # Kaggle Tesla T4 is Turing SM 7.5 (no hardware bf16 Tensor Cores -> use FP16); RTX 4070 Super is Ada SM 8.9 -> BF16
    return major >= 8 and torch.cuda.is_bf16_supported()


def build_model_and_tokenizer(args: argparse.Namespace):
    import torch
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training  # type: ignore
    from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig  # type: ignore

    arch_pre = resolve_architecture_profile(args.model, precision_mode=args.precision_mode)
    if arch_pre["is_dory2"] and sys.platform == "win32":
        raise RuntimeError(
            "nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 uses Linux Triton `fla` chunked Gated DeltaProduct kernels. "
            "Run inside WSL2 Ubuntu-24.04 (`~/.venvs/dory2` with transformers PR #52466) or Linux Kaggle `2x T4`!"
        )

    cfg_probe = AutoConfig.from_pretrained(args.model, trust_remote_code=True)
    model_type = getattr(cfg_probe, "model_type", "")
    arch = resolve_architecture_profile(args.model, model_type=model_type, precision_mode=args.precision_mode)

    use_bf16 = is_native_bf16_gpu()
    compute_dtype = torch.bfloat16 if use_bf16 else torch.float16

    world_size = int(os.environ.get("WORLD_SIZE", "1"))
    local_rank = int(os.environ.get("LOCAL_RANK", "0"))
    if args.sharding == "balanced-2gpu" and world_size == 1:
        device_map: Any = "balanced"
    elif world_size > 1:
        device_map = {"": local_rank}
    else:
        device_map = {"": 0} if torch.cuda.is_available() else None

    tokenizer = AutoTokenizer.from_pretrained(args.model, trust_remote_code=True)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    q_cfg = None
    if args.precision_mode == "qlora-4bit":
        q_cfg = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=compute_dtype,
        )

    model = AutoModelForCausalLM.from_pretrained(
        args.model,
        quantization_config=q_cfg,
        torch_dtype=compute_dtype,
        device_map=device_map,
        trust_remote_code=True,
    )
    model.config.use_cache = False

    if args.precision_mode == "fft":
        return model, tokenizer, use_bf16, False

    if args.precision_mode == "qlora-4bit":
        model = prepare_model_for_kbit_training(
            model,
            use_gradient_checkpointing=True,
            gradient_checkpointing_kwargs={"use_reentrant": False},
        )

    lora_r = arch["default_r"] if arch["is_dory2"] else args.lora_r
    lora_alpha = lora_r * 2 if arch["is_dory2"] else args.lora_alpha

    peft_cfg = LoraConfig(
        r=lora_r,
        lora_alpha=lora_alpha,
        lora_dropout=0.0,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=arch["target_modules"],
    )
    model = get_peft_model(model, peft_cfg)
    return model, tokenizer, use_bf16, False


def run_sft(args: argparse.Namespace, train_raw: list[dict[str, Any]], valid_raw: list[dict[str, Any]]) -> None:
    from datasets import Dataset  # type: ignore
    from trl import SFTConfig, SFTTrainer  # type: ignore

    model, tokenizer, use_bf16, is_unsloth = build_model_and_tokenizer(args)

    sft_sig = inspect.signature(SFTConfig.__init__).parameters
    supports_completion_only = "completion_only_loss" in sft_sig

    if supports_completion_only:
        train_ds = Dataset.from_list([{"prompt": r["messages"][:2], "completion": [r["messages"][2]]} for r in train_raw])
        valid_ds = Dataset.from_list([{"prompt": r["messages"][:2], "completion": [r["messages"][2]]} for r in valid_raw])
    else:
        train_ds = Dataset.from_list(
            [{"text": tokenizer.apply_chat_template(r["messages"], tokenize=False, add_generation_prompt=False)} for r in train_raw]
        )
        valid_ds = Dataset.from_list(
            [{"text": tokenizer.apply_chat_template(r["messages"], tokenize=False, add_generation_prompt=False)} for r in valid_raw]
        )

    lr = 5e-5 if args.precision_mode == "fft" else args.lr
    cfg_kwargs: dict[str, Any] = {
        "output_dir": args.output_dir,
        "per_device_train_batch_size": args.batch_size,
        "per_device_eval_batch_size": args.batch_size,
        "gradient_accumulation_steps": args.grad_accum,
        "num_train_epochs": args.epochs,
        "learning_rate": lr,
        "lr_scheduler_type": "cosine",
        "warmup_ratio": 0.06,
        "weight_decay": 0.01,
        "max_grad_norm": 1.0,
        "optim": "paged_adamw_8bit" if args.precision_mode != "fft" else "adamw_torch_fused",
        "fp16": not use_bf16,
        "bf16": use_bf16,
        "gradient_checkpointing": True,
        "gradient_checkpointing_kwargs": {"use_reentrant": False},
        "ddp_find_unused_parameters": False,
        "logging_steps": 10,
        "eval_strategy": "steps",
        "eval_steps": 40,
        "save_strategy": "epoch",
        "save_total_limit": 2,
        "seed": 3407,
        "report_to": "none",
    }
    if "max_length" in sft_sig:
        cfg_kwargs["max_length"] = args.max_seq_length
    elif "max_seq_length" in sft_sig:
        cfg_kwargs["max_seq_length"] = args.max_seq_length

    if supports_completion_only:
        cfg_kwargs["completion_only_loss"] = True
        cfg_kwargs["packing"] = False
    elif "dataset_text_field" in sft_sig:
        cfg_kwargs["dataset_text_field"] = "text"

    sft_cfg = SFTConfig(**cfg_kwargs)
    trainer = SFTTrainer(
        model=model,
        processing_class=tokenizer,
        train_dataset=train_ds,
        eval_dataset=valid_ds,
        args=sft_cfg,
    )
    trainer.train()

    if trainer.is_world_process_zero():
        trainer.save_model(args.output_dir)
        tokenizer.save_pretrained(args.output_dir)
        print(f"[SFT] Saved adapter to {args.output_dir}")
        if args.merge_16bit and args.precision_mode != "fft":
            merged_dir = f"{args.output_dir}-merged16"
            merged = model.merge_and_unload()
            merged.save_pretrained(merged_dir, safe_serialization=True)
            tokenizer.save_pretrained(merged_dir)
            print(f"[SFT] Saved merged 16-bit model to {merged_dir}")
        if args.export_gguf and is_unsloth:
            gguf_dir = f"{args.output_dir}-gguf"
            model.save_pretrained_gguf(gguf_dir, tokenizer, quantization_method="q4_k_m")
            print(f"[GGUF] Exported Q4_K_M GGUF to {gguf_dir}")


def run_grpo(args: argparse.Namespace, train_raw: list[dict[str, Any]]) -> None:
    from datasets import Dataset  # type: ignore
    from trl import GRPOConfig, GRPOTrainer  # type: ignore

    model, tokenizer, use_bf16, _ = build_model_and_tokenizer(args)

    prompts_data = [
        {
            "prompt": r["messages"][:2],
            "verifier_opts_json": json.dumps(verifier_options_for_row(r, tolerance_ratio=0.08)),
        }
        for r in train_raw
    ]
    ds = Dataset.from_list(prompts_data)

    def khr3_verifier_reward_func(completions, verifier_opts_json=None, **kwargs) -> list[float]:
        codes: list[str] = []
        opts: list[dict[str, Any]] = []
        for i, comp in enumerate(completions):
            text = comp[0]["content"] if isinstance(comp, list) and comp else str(comp)
            codes.append(text)
            raw_opt = verifier_opts_json[i] if verifier_opts_json and i < len(verifier_opts_json) else "{}"
            opts.append(json.loads(raw_opt) if isinstance(raw_opt, str) else (raw_opt or {}))
        return score_completions_with_node_verifier(codes, args.verifier_root, opts)

    grpo_sig = inspect.signature(GRPOConfig.__init__).parameters
    g_kwargs: dict[str, Any] = {
        "output_dir": f"{args.output_dir}-grpo",
        "learning_rate": 5e-6,
        "per_device_train_batch_size": 1,
        "gradient_accumulation_steps": args.grad_accum,
        "num_generations": args.grpo_generations,
        "max_completion_length": 2560,
        "max_steps": args.grpo_steps,
        "optim": "paged_adamw_8bit",
        "fp16": not use_bf16,
        "bf16": use_bf16,
        "logging_steps": 5,
        "save_steps": 50,
        "report_to": "none",
    }
    if "beta" in grpo_sig:
        g_kwargs["beta"] = args.grpo_beta
    if "max_prompt_length" in grpo_sig:
        g_kwargs["max_prompt_length"] = 768

    grpo_cfg = GRPOConfig(**g_kwargs)
    trainer = GRPOTrainer(
        model=model,
        processing_class=tokenizer,
        reward_funcs=[khr3_verifier_reward_func],
        args=grpo_cfg,
        train_dataset=ds,
    )
    trainer.train()
    if trainer.is_world_process_zero():
        trainer.save_model(f"{args.output_dir}-grpo")
        print(f"[GRPO] Saved RLVR-refined adapter to {args.output_dir}-grpo")


def run_dry_run(args: argparse.Namespace, train_rows: list[dict[str, Any]], valid_rows: list[dict[str, Any]]) -> None:
    # 1. Verify architecture hooks for all 3 flagship 2B-4B models
    q35 = resolve_architecture_profile("Qwen/Qwen3.5-2B")
    q25 = resolve_architecture_profile("Qwen/Qwen2.5-Coder-3B-Instruct")
    dory = resolve_architecture_profile("nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16")
    assert q35["target_modules"] == "all-linear"
    assert q25["target_modules"] == "all-linear"
    assert dory["target_modules"] == DORY2_MIXER_TARGET_REGEX and dory["preserves_loop_conditioning"] is True
    active_arch = resolve_architecture_profile(args.model, precision_mode=args.precision_mode)
    print(f"[Dry-Run] Active model profile ({args.model}): {active_arch}")

    # 2. Verify zero baseAssetId leakage when baseAssetId is present
    train_base = {r["baseAssetId"] for r in train_rows if "baseAssetId" in r}
    valid_base = {r["baseAssetId"] for r in valid_rows if "baseAssetId" in r}
    overlap = train_base & valid_base
    assert not overlap, f"FATAL baseAssetId split leakage detected: {sorted(overlap)[:5]}"

    # 3. Sample stratified valid rows (covering YAML, JSON, and/or ESM) and score via Node @khr3@0.31.0 RLVR bridge
    by_fmt: dict[str, list[dict[str, Any]]] = {}
    for r in valid_rows:
        fmt_key = r.get("completionFormat", "esm")
        by_fmt.setdefault(fmt_key, []).append(r)

    sampled: list[dict[str, Any]] = []
    for fmt_rows in by_fmt.values():
        sampled.extend(fmt_rows[:4])
    if not sampled:
        sampled = valid_rows[:8]

    sample_codes = [r["messages"][2]["content"] for r in sampled]
    sample_opts = [verifier_options_for_row(r) for r in sampled]
    rewards = score_completions_with_node_verifier(sample_codes, args.verifier_root, sample_opts)
    print(
        f"[Dry-Run] Format='{args.format}' | train={len(train_rows)}, valid={len(valid_rows)} | "
        f"sampled={len(sampled)} across {list(by_fmt.keys())} -> Node @khr3@0.31.0 RLVR rewards: {rewards}"
    )
    assert all(r >= 0.95 for r in rewards), f"Expected all rewards >= 0.95, got {rewards}"
    print("[Dry-Run] Passed 100%!")


def main() -> None:
    args = parse_args()
    train_paths, valid_paths = resolve_split_files(args)
    train_rows = load_jsonl_rows(train_paths)
    valid_rows = load_jsonl_rows(valid_paths)
    print(
        f"Loaded {len(train_rows)} train rows and {len(valid_rows)} valid rows "
        f"(format={args.format}, total={len(train_rows) + len(valid_rows)})."
    )

    if args.dry_run:
        run_dry_run(args, train_rows, valid_rows)
        return

    if args.mode == "sft":
        run_sft(args, train_rows, valid_rows)
    else:
        run_grpo(args, train_rows)


if __name__ == "__main__":
    main()
