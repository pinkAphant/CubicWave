# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "torch",
#   "transformers>=4.49,<5.0",
#   "peft>=0.15",
#   "accelerate",
#   "huggingface_hub",
#   "gguf",
#   "sentencepiece",
#   "protobuf",
# ]
# ///
"""Merge pifreak/sand3d-c12-qwen2.5-coder-7b-v4-lora into Qwen2.5-Coder-7B-Instruct and export Q8_0 GGUF + Modelfile."""
import subprocess
from pathlib import Path

import torch
from huggingface_hub import HfApi
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

BASE = "Qwen/Qwen2.5-Coder-7B-Instruct"
LORA = "pifreak/sand3d-c12-qwen2.5-coder-7b-v4-lora"
OUT = "pifreak/sand3d-c12-qwen2.5-coder-7b-v4"

print(f"[export] loading {BASE} + {LORA}...", flush=True)
tok = AutoTokenizer.from_pretrained(LORA)
base = AutoModelForCausalLM.from_pretrained(BASE, torch_dtype=torch.bfloat16, low_cpu_mem_usage=True)
merged = PeftModel.from_pretrained(base, LORA).merge_and_unload()

Path("/tmp/merged").mkdir(parents=True, exist_ok=True)
merged.save_pretrained("/tmp/merged", safe_serialization=True)
tok.save_pretrained("/tmp/merged")

api = HfApi()
api.create_repo(OUT, private=True, exist_ok=True)
api.upload_folder(repo_id=OUT, folder_path="/tmp/merged", commit_message="merged bf16 from best-checkpoint v4 LoRA (eval_loss=0.5860)")
print("PUSHED MERGED:", OUT, flush=True)

Path("/tmp/gguf").mkdir(parents=True, exist_ok=True)
subprocess.run(["git", "clone", "--depth", "1", "https://github.com/ggml-org/llama.cpp.git", "/tmp/llama.cpp"], check=True)
gguf_file = "/tmp/gguf/cubicwave-sand3d-7b-v4-q8_0.gguf"
subprocess.run(["python", "/tmp/llama.cpp/convert_hf_to_gguf.py", "/tmp/merged", "--outfile", gguf_file, "--outtype", "q8_0"], check=True)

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
    f"# {OUT}-GGUF\n\nMerged Q8_0 GGUF (~8.1 GB, fits 100% in RTX 4070 Super 12 GB VRAM) from 2-stage LoRA (best eval_loss=0.5860, 85.29% tok acc).\n\n"
    "## Windows 11 RTX 4070 Super Quickstart\n"
    "```powershell\n"
    f"hf download {OUT}-GGUF --local-dir C:\\AI\\cubicwave-sand3d-7b-v4\n"
    "cd C:\\AI\\cubicwave-sand3d-7b-v4\n"
    "ollama create cubicwave-sand3d -f Modelfile\n"
    "```\n"
)

api.create_repo(OUT + "-GGUF", private=True, exist_ok=True)
api.upload_folder(repo_id=OUT + "-GGUF", folder_path="/tmp/gguf", commit_message="Q8_0 GGUF + Modelfile for RTX 4070 Super")
print("PUSHED GGUF:", OUT + "-GGUF", flush=True)
