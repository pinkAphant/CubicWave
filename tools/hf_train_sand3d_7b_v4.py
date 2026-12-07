# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "torch",
#   "transformers>=4.49,<5.0",
#   "trl>=0.24",
#   "peft>=0.15",
#   "datasets",
#   "accelerate",
#   "huggingface_hub",
#   "gguf",
#   "sentencepiece",
#   "protobuf",
# ]
# ///
"""2-Stage LoRA SFT of Qwen2.5-Coder-7B-Instruct on Sandflow (Stage 1) + CubicWave C12 & Repair (Stage 2),
with automatic best-checkpoint selection and Q8_0 GGUF + Ollama Modelfile export for RTX 4070 Super.

Smoke test (~3 min):
  hf jobs uv run --flavor a100-large --timeout 30m --secrets HF_TOKEN -e SMOKE=1 tools/hf_train_sand3d_7b_v4.py
Full run (~45-60 min, ~$2-3 on A100-large):
  hf jobs uv run --flavor a100-large --timeout 3h --secrets HF_TOKEN tools/hf_train_sand3d_7b_v4.py
"""
import json
import os
import subprocess
from pathlib import Path

import torch
from datasets import load_dataset
from huggingface_hub import HfApi
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import SFTConfig, SFTTrainer

BASE = os.environ.get("BASE", "Qwen/Qwen2.5-Coder-7B-Instruct")
DATA = os.environ.get("DATA", "pifreak/cubicwave-sand3d-v4")
OUT = os.environ.get("OUT", "pifreak/sand3d-c12-qwen2.5-coder-7b-v4")
SMOKE = os.environ.get("SMOKE") == "1"
S1_EPOCHS = float(os.environ.get("S1_EPOCHS", "1.0"))
S2_EPOCHS = float(os.environ.get("S2_EPOCHS", "2.5"))

print(f"[v4] BASE={BASE} DATA={DATA} OUT={OUT} SMOKE={SMOKE}", flush=True)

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
    r=32,
    lora_alpha=64,
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules="all-linear",
)
model = get_peft_model(model, peft_cfg)
model.print_trainable_parameters()

# ---------------------------------------------------------------------------
# Stage 1: Sandflow API grammar lock-in (~8k AST-verified sand3d programs)
# ---------------------------------------------------------------------------
print("[v4] === STAGE 1: Sandflow API lock-in ===", flush=True)
s1_cfg = SFTConfig(
    output_dir="/tmp/stage1",
    max_length=4096,
    num_train_epochs=S1_EPOCHS,
    max_steps=5 if SMOKE else -1,
    per_device_train_batch_size=4,
    gradient_accumulation_steps=4,
    learning_rate=1.5e-4,
    lr_scheduler_type="cosine",
    warmup_steps=5 if SMOKE else 25,
    bf16=True,
    gradient_checkpointing=True,
    logging_steps=5 if SMOKE else 20,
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
# Stage 2: Clean CubicWave C12 + Work Orders + Multi-Turn Repair (best ckpt)
# ---------------------------------------------------------------------------
print("[v4] === STAGE 2: CubicWave C12 + Repair ===", flush=True)
s2_cfg = SFTConfig(
    output_dir="/tmp/stage2",
    max_length=6144,
    num_train_epochs=S2_EPOCHS,
    max_steps=5 if SMOKE else -1,
    per_device_train_batch_size=4,
    gradient_accumulation_steps=2,
    learning_rate=5e-5,
    lr_scheduler_type="cosine",
    warmup_steps=2 if SMOKE else 15,
    bf16=True,
    gradient_checkpointing=True,
    logging_steps=5 if SMOKE else 10,
    eval_strategy="steps",
    eval_steps=5 if SMOKE else 30,
    save_strategy="steps",
    save_steps=5 if SMOKE else 30,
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
print("[v4] final best-checkpoint eval:", json.dumps(metrics), flush=True)

if SMOKE:
    print("SMOKE OK", flush=True)
    raise SystemExit(0)

# ---------------------------------------------------------------------------
# Save LoRA, Merge BF16, Export Q8_0 GGUF + Ollama Modelfile for RTX 4070S
# ---------------------------------------------------------------------------
api = HfApi()
summary = (
    f"2-stage LoRA r32 on {BASE} (S1 {len(ds['s1'])} Sandflow + S2 {len(ds['s2_train'])} CubicWave/repair), "
    f"best eval_loss={metrics.get('eval_loss', 0):.4f}, tok_acc={metrics.get('eval_mean_token_accuracy', 0):.4f}"
)

Path("/tmp/lora").mkdir(parents=True, exist_ok=True)
s2_trainer.model.save_pretrained("/tmp/lora")
tok.save_pretrained("/tmp/lora")
api.create_repo(OUT + "-lora", private=True, exist_ok=True)
api.upload_folder(repo_id=OUT + "-lora", folder_path="/tmp/lora", commit_message=summary)
print("PUSHED LORA:", OUT + "-lora", flush=True)

merged = s2_trainer.model.merge_and_unload()
Path("/tmp/merged").mkdir(parents=True, exist_ok=True)
merged.save_pretrained("/tmp/merged", safe_serialization=True)
tok.save_pretrained("/tmp/merged")
api.create_repo(OUT, private=True, exist_ok=True)
api.upload_folder(repo_id=OUT, folder_path="/tmp/merged", commit_message="merged bf16: " + summary)
print("PUSHED MERGED:", OUT, flush=True)

# Export Q8_0 GGUF (~8.1 GB — fits 100% in RTX 4070 Super 12 GB VRAM!)
print("[v4] exporting Q8_0 GGUF via llama.cpp convert_hf_to_gguf.py...", flush=True)
Path("/tmp/gguf").mkdir(parents=True, exist_ok=True)
subprocess.run(
    ["git", "clone", "--depth", "1", "https://github.com/ggml-org/llama.cpp.git", "/tmp/llama.cpp"],
    check=True,
)
gguf_file = "/tmp/gguf/cubicwave-sand3d-7b-v4-q8_0.gguf"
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

modelfile = """FROM ./cubicwave-sand3d-7b-v4-q8_0.gguf

TEMPLATE \"\"\"{{- if .Messages }}{{- if .System }}<|im_start|>system
{{ .System }}<|im_end|>
{{ end }}{{- range $i, $_ := .Messages }}{{- $last := eq (len (slice $.Messages $i)) 1 -}}{{- if eq .Role "user" }}<|im_start|>user
{{ .Content }}<|im_end|>
{{ else if eq .Role "assistant" }}<|im_start|>assistant
{{ .Content }}{{ if not $last }}<|im_end|>
{{ end }}{{ end }}{{- if and (ne .Role "assistant") $last }}<|im_start|>assistant
{{ end }}{{- end }}{{- else }}{{- if .System }}<|im_start|>system
{{ .System }}<|im_end|>
{{ end }}{{- if .Prompt }}<|im_start|>user
{{ .Prompt }}<|im_end|>
{{ end }}<|im_start|>assistant
{{ end }}{{ .Response }}{{ if .Response }}<|im_end|>{{ end }}\"\"\"

PARAMETER temperature 0.2
PARAMETER top_p 0.9
PARAMETER repeat_penalty 1.0
PARAMETER num_ctx 8192
PARAMETER stop "<|im_start|>"
PARAMETER stop "<|im_end|>"
PARAMETER stop "<|endoftext|>"

SYSTEM \"\"\"You write deterministic `sand3d` 1.7.0 Python programs in integer millimetres (floor z=0, unique primitive names, real CSG cuts/lofts, no floating sub-8mm wafers). Short briefs are complete requests: choose any missing dimensions yourself, never ask or stall. Every part touches another. Pass solids to join/assembly as separate args, never a list. Return ONLY valid Python code defining `def build():`.\"\"\"
"""
Path("/tmp/gguf/Modelfile").write_text(modelfile)
Path("/tmp/gguf/README.md").write_text(
    f"# {OUT}-GGUF\n\n{summary}\n\n"
    "## Windows 11 RTX 4070 Super (12 GB VRAM) Quickstart\n"
    "```powershell\n"
    f"hf download {OUT}-GGUF --local-dir C:\\AI\\cubicwave-sand3d-7b-v4\n"
    "cd C:\\AI\\cubicwave-sand3d-7b-v4\n"
    "ollama create cubicwave-sand3d -f Modelfile\n"
    "```\n"
)

api.create_repo(OUT + "-GGUF", private=True, exist_ok=True)
api.upload_folder(repo_id=OUT + "-GGUF", folder_path="/tmp/gguf", commit_message="Q8_0 GGUF + Modelfile: " + summary)
print("PUSHED GGUF:", OUT + "-GGUF", flush=True)
