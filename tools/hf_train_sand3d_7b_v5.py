# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "torch",
#   "transformers>=4.49,<5.0",
#   "trl>=0.24",
#   "peft>=0.15",
#   "datasets",
#   "accelerate",
#   "huggingface_hub[hf_transfer]",
#   "gguf",
#   "sentencepiece",
#   "protobuf",
# ]
# ///
"""2-Stage LoRA r=64 SFT of Qwen2.5-Coder-7B-Instruct on 100% compiler-verified KHR Sand3D v5 dataset,
with immediate LoRA checkpoint push, BF16 merge to `pifreak/Qwen2.5-Coder-7B-Sand3D-KHR` (for ZeroGPU Space),
and `Q8_0` GGUF + positive-prose Ollama `Modelfile` export for RTX 4070 Super.

Launch on Hugging Face Jobs H200 (~25-35 min, ~$2.50-$3.00):
  hf jobs uv run --flavor h200 --timeout 2h --detach --secrets HF_TOKEN tools/hf_train_sand3d_7b_v5.py
"""
from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path

os.environ.setdefault("HF_HUB_ENABLE_HF_TRANSFER", "1")

import torch
from datasets import load_dataset
from huggingface_hub import HfApi
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import SFTConfig, SFTTrainer

BASE = os.environ.get("BASE", "Qwen/Qwen2.5-Coder-7B-Instruct")
DATA = os.environ.get("DATA", "pifreak/cubicwave-sand3d-v5")
PUBLIC_MODEL = os.environ.get("PUBLIC_MODEL", "pifreak/Qwen2.5-Coder-7B-Sand3D-KHR")
OUT = os.environ.get("OUT", "pifreak/sand3d-c12-qwen2.5-coder-7b-v5")
SMOKE = os.environ.get("SMOKE") == "1"
S1_EPOCHS = float(os.environ.get("S1_EPOCHS", "2.0"))
S2_EPOCHS = float(os.environ.get("S2_EPOCHS", "3.0"))

LORA_SFT_SYSTEM = (
    "You write deterministic `sand3d` 1.7.0 Python CAD programs in integer millimetres "
    "(seat lowest base at z=0, give every primitive a unique descriptive name and >=10mm thickness, "
    "carve cavities with `s3d.cut` or `s3d.shell`, and connect every part flush at 0mm contact). "
    "Commit directly to concrete dimensions for terse briefs, unpack parts as separate arguments to "
    "`s3d.assembly(id, *parts)` or `s3d.group(name, *parts)`, and return valid Python defining `def build():`."
)

# Enforce positive-prose invariant at job startup
_BANNED = re.compile(r"\b(never|don't|do not|cannot|can't|avoid|prohibited|forbidden)\b", re.IGNORECASE)
assert _BANNED.search(LORA_SFT_SYSTEM) is None, "LORA_SFT_SYSTEM violated positive-prose contract!"

print(f"[v5] BASE={BASE} DATA={DATA} PUBLIC_MODEL={PUBLIC_MODEL} OUT={OUT} SMOKE={SMOKE}", flush=True)
if torch.cuda.is_available():
    print(f"[v5] GPU: {torch.cuda.get_device_name(0)} ({torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB)", flush=True)

tok = AutoTokenizer.from_pretrained(BASE)
if tok.pad_token is None:
    tok.pad_token = tok.eos_token

ds = load_dataset(
    DATA,
    data_files={
        "s1": "data/stage1_train.jsonl",
        "s2_train": "data/stage2_train.jsonl",
        "s2_valid": "data/stage2_valid.jsonl",
    },
)


def to_pc(row):
    m = row["messages"]
    return {"prompt": m[:-1], "completion": m[-1:]}


ds = ds.map(to_pc, remove_columns=["messages"])
print(
    json.dumps({
        "s1_rows": len(ds["s1"]),
        "s2_train_rows": len(ds["s2_train"]),
        "s2_valid_rows": len(ds["s2_valid"]),
    }),
    flush=True,
)

model = AutoModelForCausalLM.from_pretrained(
    BASE,
    torch_dtype=torch.bfloat16,
    attn_implementation="sdpa",
)
model.config.use_cache = False

peft_cfg = LoraConfig(
    r=64,
    lora_alpha=128,
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules="all-linear",
)
model = get_peft_model(model, peft_cfg)
model.print_trainable_parameters()

# ---------------------------------------------------------------------------
# Stage 1: 100% KHR-Export-Verified Sandflow API & Geometry Grammar Lock-In
# ---------------------------------------------------------------------------
print("[v5] === STAGE 1: Verified Sandflow KHR Grammar Lock-In ===", flush=True)
s1_cfg = SFTConfig(
    output_dir="/tmp/stage1",
    max_length=4096,
    num_train_epochs=S1_EPOCHS,
    max_steps=5 if SMOKE else -1,
    per_device_train_batch_size=8,
    gradient_accumulation_steps=2,
    learning_rate=1.5e-4,
    lr_scheduler_type="cosine",
    warmup_steps=5 if SMOKE else 20,
    bf16=True,
    gradient_checkpointing=True,
    logging_steps=5 if SMOKE else 15,
    eval_strategy="no",
    save_strategy="no",
    report_to="none",
    completion_only_loss=True,
)
s1_trainer = SFTTrainer(
    model=model,
    args=s1_cfg,
    train_dataset=ds["s1"],
    processing_class=tok,
)
s1_trainer.train()

# ---------------------------------------------------------------------------
# Stage 2: Verified CubicWave C12 + Articulated KHR Archetypes + Single-Turn Repair
# ---------------------------------------------------------------------------
print("[v5] === STAGE 2: CubicWave C12 + Articulated KHR Archetypes + Repair ===", flush=True)
s2_cfg = SFTConfig(
    output_dir="/tmp/stage2",
    max_length=6144,
    num_train_epochs=S2_EPOCHS,
    max_steps=5 if SMOKE else -1,
    per_device_train_batch_size=4,
    gradient_accumulation_steps=2,
    learning_rate=5e-5,
    lr_scheduler_type="cosine",
    warmup_steps=2 if SMOKE else 20,
    bf16=True,
    gradient_checkpointing=True,
    logging_steps=5 if SMOKE else 15,
    eval_strategy="steps",
    eval_steps=5 if SMOKE else 40,
    save_strategy="steps",
    save_steps=5 if SMOKE else 40,
    save_total_limit=2,
    load_best_model_at_end=True,
    metric_for_best_model="eval_loss",
    greater_is_better=False,
    report_to="none",
    completion_only_loss=True,
)
s2_trainer = SFTTrainer(
    model=model,
    args=s2_cfg,
    train_dataset=ds["s2_train"],
    eval_dataset=ds["s2_valid"],
    processing_class=tok,
)
s2_trainer.train()
metrics = s2_trainer.evaluate()
print("[v5] final best-checkpoint eval:", json.dumps(metrics), flush=True)

if SMOKE:
    print("SMOKE OK", flush=True)
    raise SystemExit(0)

# ---------------------------------------------------------------------------
# 1. Checkpoint LoRA Adapter Immediately
# ---------------------------------------------------------------------------
api = HfApi()
eval_loss = metrics.get("eval_loss", 0.0)
tok_acc = metrics.get("eval_mean_token_accuracy", 0.0)
summary = (
    f"v5 2-stage LoRA r64 on {BASE} (S1 {len(ds['s1'])} KHR-verified Sandflow + "
    f"S2 {len(ds['s2_train'])} CubicWave/articulated-KHR/single-turn-repair), "
    f"best eval_loss={eval_loss:.4f}, tok_acc={tok_acc:.4f}"
)

Path("/tmp/lora").mkdir(parents=True, exist_ok=True)
s2_trainer.model.save_pretrained("/tmp/lora")
tok.save_pretrained("/tmp/lora")
api.create_repo(OUT + "-lora", private=True, exist_ok=True)
api.upload_folder(repo_id=OUT + "-lora", folder_path="/tmp/lora", commit_message=summary)
print("PUSHED LORA:", OUT + "-lora", flush=True)

# ---------------------------------------------------------------------------
# 2. Merge BF16 & Push to Public ZeroGPU Model (`pifreak/Qwen2.5-Coder-7B-Sand3D-KHR`) + Private Archive
# ---------------------------------------------------------------------------
merged = s2_trainer.model.merge_and_unload()
Path("/tmp/merged").mkdir(parents=True, exist_ok=True)
merged.save_pretrained("/tmp/merged", safe_serialization=True)
tok.save_pretrained("/tmp/merged")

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

Compiler-verified 2-stage LoRA (`r=64`, `alpha=128`) fine-tune of `{BASE}` for deterministic `sand3d` 1.7.0 procedural CAD -> Khronos-valid `.glb` synthesis (`KHR_physics_rigid_bodies`, `KHR_implicit_shapes`, `KHR_interactivity`).

- **Stage 1 ({len(ds['s1'])} rows):** 100% `export_khr` + `BVHTree` contact + Z-fighting verified Sandflow CAD/SimReady/Articraft modules with measured millimetre bounding boxes and exported joint names.
- **Stage 2 ({len(ds['s2_train'])} rows):** Verified `CubicWave` C12 architecture & articulated props + parameterized KHR door/window/vanity/gate/chest archetypes + single-turn diagnostic repair examples.
- **Best Checkpoint Metrics:** `eval_loss = {eval_loss:.4f}`, `eval_mean_token_accuracy = {tok_acc:.4f}`.
- **Live Explorer & Compiler Space:** https://huggingface.co/spaces/pifreak/No-Fake-Doors
- **GGUF (`Q8_0`) + Positive-Prose Ollama `Modelfile`:** included under `gguf/` (`cubicwave-sand3d-7b-v5-q8_0.gguf`).

## Affirmative System Prompt
```text
{LORA_SFT_SYSTEM}
```
"""
assert _BANNED.search(model_card) is None, "Model card violated positive-prose contract!"
Path("/tmp/merged/README.md").write_text(model_card, encoding="utf-8")

api.create_repo(PUBLIC_MODEL, private=False, exist_ok=True)
api.upload_folder(
    repo_id=PUBLIC_MODEL,
    folder_path="/tmp/merged",
    commit_message="v5 merged bf16: " + summary,
)
print("PUSHED PUBLIC MERGED:", PUBLIC_MODEL, flush=True)

api.create_repo(OUT, private=True, exist_ok=True)
api.upload_folder(
    repo_id=OUT,
    folder_path="/tmp/merged",
    commit_message="v5 merged bf16: " + summary,
)
print("PUSHED ARCHIVE MERGED:", OUT, flush=True)

# ---------------------------------------------------------------------------
# 3. Export Q8_0 GGUF (~8.1 GB for 12 GB RTX 4070 Super) + Positive-Prose Modelfile
# ---------------------------------------------------------------------------
print("[v5] exporting Q8_0 GGUF via llama.cpp convert_hf_to_gguf.py...", flush=True)
Path("/tmp/gguf").mkdir(parents=True, exist_ok=True)
subprocess.run(
    ["git", "clone", "--depth", "1", "https://github.com/ggml-org/llama.cpp.git", "/tmp/llama.cpp"],
    check=True,
)
gguf_name = "cubicwave-sand3d-7b-v5-q8_0.gguf"
gguf_file = f"/tmp/gguf/{gguf_name}"
subprocess.run(
    [
        "python",
        "/tmp/llama.cpp/convert_hf_to_gguf.py",
        "/tmp/merged",
        "--outfile",
        gguf_file,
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
assert _BANNED.search(modelfile) is None, "Modelfile violated positive-prose contract!"
Path("/tmp/gguf/Modelfile").write_text(modelfile, encoding="utf-8")
Path("/tmp/gguf/README.md").write_text(
    f"# {OUT}-GGUF\n\n{summary}\n\n"
    "## Windows 11 RTX 4070 Super (12 GB VRAM) Quickstart\n"
    "```powershell\n"
    f"hf download {PUBLIC_MODEL} --include \"gguf/*\" --local-dir C:\\AI\\cubicwave-sand3d-7b-v5\n"
    "cd C:\\AI\\cubicwave-sand3d-7b-v5\\gguf\n"
    "ollama create cubicwave-sand3d -f Modelfile\n"
    "```\n",
    encoding="utf-8",
)

api.upload_folder(
    repo_id=PUBLIC_MODEL,
    folder_path="/tmp/gguf",
    path_in_repo="gguf",
    commit_message="v5 Q8_0 GGUF + positive-prose Modelfile: " + summary,
)
print("PUSHED PUBLIC GGUF:", PUBLIC_MODEL + "/gguf", flush=True)

api.create_repo(OUT + "-GGUF", private=True, exist_ok=True)
api.upload_folder(
    repo_id=OUT + "-GGUF",
    folder_path="/tmp/gguf",
    commit_message="v5 Q8_0 GGUF + positive-prose Modelfile: " + summary,
)
print("PUSHED ARCHIVE GGUF:", OUT + "-GGUF", flush=True)
print("[v5] ALL TRAINING + MERGE + GGUF EXPORTS COMPLETE!", flush=True)
