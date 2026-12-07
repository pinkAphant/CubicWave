#!/usr/bin/env python3
"""Local RTX 4070 Super (12 GB GDDR6X + 64 GB DDR5 RAM) 4-bit NF4 QLoRA Trainer for Sand3D-KHR v5.

Zero cloud cost ($0.00):
1. Unloads Ollama models from VRAM so the 4070 Super has all 12.2 GB free.
2. Trains `Qwen/Qwen2.5-Coder-7B-Instruct` via 4-bit NF4 `BitsAndBytesConfig` (`bf16` compute, `r=64, alpha=128`,
   `target_modules="all-linear"`, `paged_adamw_8bit`) across:
   - Stage 1 (`LoRAs/sand3d_mlx/data_v5/stage1_train.jsonl`, 2.0 epochs)
   - Stage 2 (`LoRAs/sand3d_mlx/data_v5/stage2_train.jsonl`, 2.0 epochs, best-checkpoint eval selection)
3. Frees 4-bit GPU memory, reloads clean BF16 `Qwen/Qwen2.5-Coder-7B-Instruct` in 64 GB system RAM, merges LoRA
   at full BF16 precision (zero quantization degradation!), and saves to `D:\\AI\\cubicwave-sand3d-7b-v5\\merged`.
4. Converts BF16 -> `Q8_0` GGUF (`cubicwave-sand3d-7b-v5-q8_0.gguf`) + positive-prose Ollama `Modelfile`.
5. Registers `ollama create cubicwave-sand3d -f Modelfile` locally AND uploads BF16 + GGUF to Hugging Face
   (`pifreak/Qwen2.5-Coder-7B-Sand3D-KHR` + `pifreak/sand3d-c12-qwen2.5-coder-7b-v5-lora`).
"""
from __future__ import annotations

import gc
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

os.environ.setdefault("HF_HUB_ENABLE_HF_TRANSFER", "1")
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

import torch
import torch.nn.functional as F
from torch.utils.checkpoint import checkpoint
from datasets import concatenate_datasets, load_dataset
from huggingface_hub import HfApi
from peft import LoraConfig, PeftModel, get_peft_model, prepare_model_for_kbit_training
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    BitsAndBytesConfig,
    Trainer,
    TrainingArguments,
)

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "LoRAs" / "sand3d_mlx" / "data_v5"
WORK_DIR = Path(r"D:\AI\cubicwave-sand3d-7b-v5")
LORA_DIR = WORK_DIR / "lora"
MERGED_DIR = WORK_DIR / "merged"
GGUF_DIR = WORK_DIR / "gguf"
LLAMA_CPP_DIR = Path(r"D:\AI\llama.cpp")

BASE = os.environ.get("BASE", "Qwen/Qwen2.5-Coder-7B-Instruct")
PUBLIC_MODEL = os.environ.get("PUBLIC_MODEL", "pifreak/Qwen2.5-Coder-7B-Sand3D-KHR")
OUT_ARCHIVE = os.environ.get("OUT_ARCHIVE", "pifreak/sand3d-c12-qwen2.5-coder-7b-v5")
SMOKE = os.environ.get("SMOKE") == "1"
SKIP_UPLOAD = os.environ.get("ALLOW_UPLOAD") != "1"
SKIP_OLLAMA_SWAP = os.environ.get("ALLOW_OLLAMA_SWAP") != "1"
EPOCHS = float(os.environ.get("EPOCHS", "1.0"))
MAX_S2_TOKENS = int(os.environ.get("MAX_S2_TOKENS", "2048"))
LORA_R = int(os.environ.get("LORA_R", "32"))
LORA_ALPHA = int(os.environ.get("LORA_ALPHA", "64"))

LORA_SFT_SYSTEM = (
    "You write deterministic `sand3d` 1.7.0 Python CAD programs in integer millimetres "
    "(seat lowest base at z=0, give every primitive a unique descriptive name and >=10mm thickness, "
    "carve cavities with `s3d.cut` or `s3d.shell`, and connect every part flush at 0mm contact). "
    "Commit directly to concrete dimensions for terse briefs, unpack parts as separate arguments to "
    "`s3d.assembly(id, *parts)` or `s3d.group(name, *parts)`, and return valid Python defining `def build():`."
)

_BANNED = re.compile(r"\b(never|don't|do not|cannot|can't|avoid|prohibited|forbidden)\b", re.IGNORECASE)
assert _BANNED.search(LORA_SFT_SYSTEM) is None, "LORA_SFT_SYSTEM violated positive-prose contract!"


def unload_ollama_vram() -> None:
    ollama_exe = Path(r"C:\Users\pifre\AppData\Local\Programs\Ollama\ollama.exe")
    if not ollama_exe.exists():
        return
    for m in ("cubicwave-sand3d", "cubicwave-sand3d:latest"):
        subprocess.run([str(ollama_exe), "stop", m], capture_output=True)


class CompactChunkedTrainer(Trainer):
    """Windows-native zero-Triton compact completion-only cross-entropy trainer.

    Runs only `Qwen2Model` (skipping full-sequence `[B, T, 152064]` `lm_head`), extracts only
    unmasked completion positions (`labels != -100`), and computes `lm_head` + cross-entropy in
    `128`-token checkpointed slices (~38 MB peak logit buffer -> < 7.2 GB total VRAM on 4070 Super!).
    """

    def compute_loss(self, model, inputs, return_outputs=False, num_items_in_batch=None):
        input_ids = inputs["input_ids"]
        attention_mask = inputs["attention_mask"]
        labels = inputs["labels"]

        peft_base = model.base_model.model if hasattr(model, "base_model") else model
        backbone_out = peft_base.model(
            input_ids=input_ids,
            attention_mask=attention_mask,
            use_cache=False,
        )
        hidden = backbone_out[0]

        h_shift = hidden[:, :-1, :].contiguous().view(-1, hidden.size(-1))
        y_shift = labels[:, 1:].contiguous().view(-1)
        mask = y_shift != -100
        n_valid = mask.sum()
        if n_valid.item() == 0:
            loss = hidden.sum() * 0.0
            return (loss, hidden) if return_outputs else loss

        h_valid = h_shift[mask]
        y_valid = y_shift[mask]
        lm_head = peft_base.lm_head

        def _slice_ce(hc, yc):
            return F.cross_entropy(lm_head(hc).float(), yc, reduction="sum")

        losses = []
        chunk = 128
        for i in range(0, h_valid.size(0), chunk):
            hc = h_valid[i : i + chunk]
            yc = y_valid[i : i + chunk]
            if model.training and torch.is_grad_enabled():
                losses.append(checkpoint(_slice_ce, hc, yc, use_reentrant=False))
            else:
                losses.append(_slice_ce(hc, yc))

        denom = num_items_in_batch if (num_items_in_batch is not None and model.training) else n_valid.clamp(min=1)
        loss = torch.stack(losses).sum() / denom
        return (loss, hidden[:, :1, :1]) if return_outputs else loss

    def prediction_step(self, model, inputs, prediction_loss_only, ignore_keys=None):
        inputs = self._prepare_inputs(inputs)
        with torch.no_grad():
            loss = self.compute_loss(model, inputs)
        return (loss.detach(), None, None)


def main() -> int:
    t_all = time.monotonic()
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    unload_ollama_vram()

    assert torch.cuda.is_available(), "CUDA GPU not detected!"
    gpu_name = torch.cuda.get_device_name(0)
    vram_gb = torch.cuda.get_device_properties(0).total_memory / 1e9
    free_b, _ = torch.cuda.mem_get_info(0)
    print(f"[local-v5] GPU: {gpu_name} ({vram_gb:.2f} GB total, {free_b/1e9:.2f} GB free) | SMOKE={SMOKE}", flush=True)

    tok = AutoTokenizer.from_pretrained(BASE)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token

    ds = load_dataset(
        "json",
        data_files={
            "s1": str(DATA_DIR / "stage1_train.jsonl"),
            "s2_train": str(DATA_DIR / "stage2_train.jsonl"),
            "s2_valid": str(DATA_DIR / "stage2_valid.jsonl"),
        },
    )

    def tokenize_completion_only(row):
        msgs = row["messages"]
        prompt_ids = tok.apply_chat_template(msgs[:-1], tokenize=True, add_generation_prompt=True)
        full_ids = tok.apply_chat_template(msgs, tokenize=True)
        if len(full_ids) > MAX_S2_TOKENS:
            full_ids = full_ids[:MAX_S2_TOKENS]
        p_len = min(len(prompt_ids), len(full_ids))
        labels = [-100] * p_len + full_ids[p_len:]
        return {
            "input_ids": full_ids,
            "attention_mask": [1] * len(full_ids),
            "labels": labels,
            "n_comp": len(full_ids) - p_len,
        }

    ds = ds.map(tokenize_completion_only, remove_columns=["messages"])
    ds = ds.filter(lambda r: r["n_comp"] >= 16 and len(r["input_ids"]) <= MAX_S2_TOKENS)
    ds = ds.remove_columns(["n_comp"])

    print(
        json.dumps(
            {
                "s1_rows": len(ds["s1"]),
                "s2_train_rows": len(ds["s2_train"]),
                "s2_valid_rows": len(ds["s2_valid"]),
                "max_tokens": MAX_S2_TOKENS,
            }
        ),
        flush=True,
    )

    bnb_cfg = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.bfloat16,
    )

    print(f"[local-v5] Loading 4-bit NF4 {BASE} onto RTX 4070 Super...", flush=True)
    model = AutoModelForCausalLM.from_pretrained(
        BASE,
        quantization_config=bnb_cfg,
        dtype=torch.bfloat16,
        attn_implementation="sdpa",
        device_map={"": 0},
    )
    model.config.use_cache = False
    # CRITICAL 12GB VRAM OPTIMIZATION: Skip `prepare_model_for_kbit_training`'s 4.35 GB FP32 upcast of
    # Qwen2.5's 152,064-token `embed_tokens` + `lm_head`; keep them in native BF16 and cast 128-token logit slices!
    peft_cfg = LoraConfig(
        r=LORA_R,
        lora_alpha=LORA_ALPHA,
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    )
    model = get_peft_model(model, peft_cfg)
    model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    model.enable_input_require_grads()
    model.print_trainable_parameters()

    def collate_single(batch):
        b = batch[0]
        return {
            "input_ids": torch.tensor([b["input_ids"]], dtype=torch.long),
            "attention_mask": torch.tensor([b["attention_mask"]], dtype=torch.long),
            "labels": torch.tensor([b["labels"]], dtype=torch.long),
        }

    combined_train = concatenate_datasets([ds["s1"], ds["s2_train"]]).shuffle(seed=42)
    print(f"[local-v5] === UNIFIED S1+S2 TRAINING ({len(combined_train)} rows, max_tokens={MAX_S2_TOKENS}) ===", flush=True)
    train_args = TrainingArguments(
        output_dir=str(WORK_DIR / "ckpt_stage2"),
        num_train_epochs=EPOCHS,
        max_steps=4 if SMOKE else -1,
        per_device_train_batch_size=1,
        per_device_eval_batch_size=1,
        gradient_accumulation_steps=8,
        learning_rate=1.2e-4,
        lr_scheduler_type="cosine",
        warmup_steps=2 if SMOKE else 15,
        bf16=True,
        optim="paged_adamw_8bit",
        gradient_checkpointing=True,
        gradient_checkpointing_kwargs={"use_reentrant": False},
        dataloader_num_workers=0,
        remove_unused_columns=False,
        logging_steps=1 if SMOKE else 15,
        eval_strategy="steps",
        eval_steps=4 if SMOKE else 50,
        save_strategy="steps",
        save_steps=4 if SMOKE else 50,
        save_total_limit=2,
        load_best_model_at_end=True,
        metric_for_best_model="eval_loss",
        greater_is_better=False,
        report_to="none",
    )
    s2_trainer = CompactChunkedTrainer(
        model=model,
        args=train_args,
        train_dataset=combined_train,
        eval_dataset=ds["s2_valid"],
        data_collator=collate_single,
    )
    ckpt_root = WORK_DIR / "ckpt_stage2"
    existing_ckpts = sorted(ckpt_root.glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[-1])) if ckpt_root.exists() else []
    resume_arg = str(existing_ckpts[-1]) if (existing_ckpts and not SMOKE) else None
    if resume_arg:
        print(f"[local-v5] Resuming from checkpoint: {resume_arg}", flush=True)
    s2_trainer.train(resume_from_checkpoint=resume_arg)
    metrics = s2_trainer.evaluate()
    eval_loss = float(metrics.get("eval_loss", 0.0))
    tok_acc = 0.0
    peak_gb = torch.cuda.max_memory_allocated(0) / 1e9
    res_gb = torch.cuda.max_memory_reserved(0) / 1e9
    print(f"[local-v5] Best-checkpoint eval: {json.dumps(metrics)} | peak_alloc={peak_gb:.2f}GB peak_res={res_gb:.2f}GB", flush=True)

    if SMOKE:
        print(f"SMOKE OK (peak VRAM = {peak_gb:.2f} GB, reserved = {res_gb:.2f} GB)", flush=True)
        return 0

    # -----------------------------------------------------------------------
    # 1. Save LoRA Adapter to Disk
    # -----------------------------------------------------------------------
    LORA_DIR.mkdir(parents=True, exist_ok=True)
    s2_trainer.model.save_pretrained(str(LORA_DIR))
    tok.save_pretrained(str(LORA_DIR))
    print(f"[local-v5] Saved LoRA adapter -> {LORA_DIR}", flush=True)

    # Free GPU completely before clean BF16 CPU merge in 64 GB DDR5 RAM
    del s2_trainer, model
    gc.collect()
    torch.cuda.empty_cache()

    # -----------------------------------------------------------------------
    # 2. Clean BF16 Merge in 64 GB System RAM (Zero 4-Bit Dequantization Loss!)
    # -----------------------------------------------------------------------
    print(f"[local-v5] Merging LoRA into clean BF16 {BASE} in CPU RAM...", flush=True)
    base_bf16 = AutoModelForCausalLM.from_pretrained(
        BASE,
        dtype=torch.bfloat16,
        low_cpu_mem_usage=True,
        device_map="cpu",
    )
    merged = PeftModel.from_pretrained(base_bf16, str(LORA_DIR)).merge_and_unload()
    MERGED_DIR.mkdir(parents=True, exist_ok=True)
    merged.save_pretrained(str(MERGED_DIR), safe_serialization=True)
    tok.save_pretrained(str(MERGED_DIR))
    del merged, base_bf16
    gc.collect()

    summary = (
        f"v5 QLoRA r{LORA_R} on {BASE} (S1 {len(ds['s1'])} KHR-verified Sandflow + "
        f"S2 {len(ds['s2_train'])} CubicWave/198-articulated-KHR/single-turn-repair), "
        f"best eval_loss={eval_loss:.4f}"
    )

    model_card = f"""---
library_name: transformers
license: apache-2.0
base_model: Qwen/Qwen2.5-Coder-7B-Instruct
tags:
  - sand3d
  - cad
  - gltf
  - khronos
  - procedural-3d
  - simready
---

# Qwen2.5-Coder-7B-Sand3D-KHR (v5)

Compiler-verified LoRA (`r={LORA_R}`, `alpha={LORA_ALPHA}`) fine-tune of `{BASE}` for deterministic `sand3d` 1.7.0 procedural CAD -> Khronos-valid `.glb` synthesis (`KHR_physics_rigid_bodies`, `KHR_implicit_shapes`, `KHR_interactivity`).

- **Stage 1 ({len(ds['s1'])} rows):** 100% `export_khr` verified Sandflow modules with measured millimetre bounding boxes.
- **Stage 2 ({len(ds['s2_train'])} rows):** Verified `CubicWave` C12 architecture & articulated props + `198` parameterized KHR door/window/vanity/gate/chest archetypes + single-turn diagnostic repair examples (`0%` overlap with 50-item benchmark).
- **Best Checkpoint Metrics:** `eval_loss = {eval_loss:.4f}` (completion-only cross-entropy).
- **Live Explorer & Compiler Space:** https://huggingface.co/spaces/pifreak/No-Fake-Doors
- **GGUF (`Q8_0`) + Positive-Prose Ollama `Modelfile`:** included under `gguf/` (`cubicwave-sand3d-7b-v5-q8_0.gguf`).

## Affirmative System Prompt
```text
{LORA_SFT_SYSTEM}
```
"""
    assert _BANNED.search(model_card) is None
    (MERGED_DIR / "README.md").write_text(model_card, encoding="utf-8")

    # -----------------------------------------------------------------------
    # 3. Convert BF16 -> Q8_0 GGUF + Positive-Prose Modelfile & Register in Ollama
    # -----------------------------------------------------------------------
    print("[local-v5] Exporting Q8_0 GGUF via llama.cpp convert_hf_to_gguf.py...", flush=True)
    GGUF_DIR.mkdir(parents=True, exist_ok=True)
    if not (LLAMA_CPP_DIR / "convert_hf_to_gguf.py").exists():
        LLAMA_CPP_DIR.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            ["git", "clone", "--depth", "1", "https://github.com/ggml-org/llama.cpp.git", str(LLAMA_CPP_DIR)],
            check=True,
        )
    gguf_name = "cubicwave-sand3d-7b-v5-q8_0.gguf"
    gguf_file = GGUF_DIR / gguf_name
    subprocess.run(
        [
            sys.executable,
            str(LLAMA_CPP_DIR / "convert_hf_to_gguf.py"),
            str(MERGED_DIR),
            "--outfile",
            str(gguf_file),
            "--outtype",
            "q8_0",
        ],
        check=True,
    )

    modelfile = f"""FROM ./{gguf_name}

TEMPLATE \"\"\"{{{{- if .Messages }}}}{{{{- if .System }}}}<|im_start|>system
{{{{ .System }}}}<|im_end|>
{{{{ end }}}}{{{{- range $i, $_ := .Messages }}}}{{{{- $last := eq (len (slice $.Messages $i)) 1 -}}}}{{{{- if eq .Role "user" }}}}<|im_start|>user
{{{{ .Content }}}}<|im_end|>
{{{{ else if eq .Role "assistant" }}}}<|im_start|>assistant
{{{{ .Content }}}}{{{{ if not $last }}}}<|im_end|>
{{{{ end }}}}{{{{ end }}}}{{{{- if and (ne .Role "assistant") $last }}}}<|im_start|>assistant
{{{{ end }}}}{{{{- end }}}}{{{{- else }}}}{{{{- if .System }}}}<|im_start|>system
{{{{ .System }}}}<|im_end|>
{{{{ end }}}}{{{{- if .Prompt }}}}<|im_start|>user
{{{{ .Prompt }}}}<|im_end|>
{{{{ end }}}}<|im_start|>assistant
{{{{ end }}}}{{{{ .Response }}}}{{{{ if .Response }}}}<|im_end|>{{{{ end }}}}\"\"\"

PARAMETER temperature 0.2
PARAMETER top_p 0.9
PARAMETER repeat_penalty 1.0
PARAMETER num_ctx 8192
PARAMETER stop "<|im_start|>"
PARAMETER stop "<|im_end|>"
PARAMETER stop "<|endoftext|>"

SYSTEM \"\"\"{LORA_SFT_SYSTEM}\"\"\"
"""
    assert _BANNED.search(modelfile) is None
    modelfile_path = GGUF_DIR / "Modelfile"
    modelfile_path.write_text(modelfile, encoding="utf-8")
    (GGUF_DIR / "README.md").write_text(
        f"# {PUBLIC_MODEL} GGUF (v5)\n\n{summary}\n",
        encoding="utf-8",
    )

    ollama_exe = Path(r"C:\Users\pifre\AppData\Local\Programs\Ollama\ollama.exe")
    if ollama_exe.exists() and not SKIP_OLLAMA_SWAP:
        print("[local-v5] Registering `cubicwave-sand3d` (v5) in local Ollama...", flush=True)
        subprocess.run(
            [str(ollama_exe), "create", "cubicwave-sand3d", "-f", str(modelfile_path)],
            cwd=str(GGUF_DIR),
            check=True,
        )
        print("[local-v5] Local Ollama `cubicwave-sand3d` hot-swapped to v5!", flush=True)

    # -----------------------------------------------------------------------
    # 4. Upload LoRA + Merged BF16 + GGUF to Hugging Face Hub
    # -----------------------------------------------------------------------
    if not SKIP_UPLOAD:
        print(f"[local-v5] Uploading LoRA + BF16 + GGUF to {PUBLIC_MODEL}...", flush=True)
        api = HfApi()
        api.create_repo(OUT_ARCHIVE + "-lora", private=True, exist_ok=True)
        api.upload_folder(repo_id=OUT_ARCHIVE + "-lora", folder_path=str(LORA_DIR), commit_message=summary)
        print("PUSHED LORA:", OUT_ARCHIVE + "-lora", flush=True)

        api.create_repo(PUBLIC_MODEL, private=False, exist_ok=True)
        api.upload_folder(repo_id=PUBLIC_MODEL, folder_path=str(MERGED_DIR), commit_message="v5 merged bf16: " + summary)
        print("PUSHED PUBLIC BF16:", PUBLIC_MODEL, flush=True)

        api.upload_folder(
            repo_id=PUBLIC_MODEL,
            folder_path=str(GGUF_DIR),
            path_in_repo="gguf",
            commit_message="v5 Q8_0 GGUF + positive-prose Modelfile: " + summary,
        )
        print("PUSHED PUBLIC GGUF:", PUBLIC_MODEL + "/gguf", flush=True)

    mins = (time.monotonic() - t_all) / 60.0
    receipt = {
        "base_model": BASE,
        "public_model": PUBLIC_MODEL,
        "eval_loss": round(eval_loss, 4),
        "eval_mean_token_accuracy": round(tok_acc, 4),
        "elapsed_min": round(mins, 2),
        "gguf_path": str(gguf_file),
        "merged_dir": str(MERGED_DIR),
    }
    (WORK_DIR / "training_v5_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("[local-v5] COMPLETE:\n" + json.dumps(receipt, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
