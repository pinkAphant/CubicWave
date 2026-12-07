# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "torch",
#   "transformers>=4.57",
#   "trl>=0.24",
#   "peft>=0.17",
#   "datasets",
#   "accelerate",
#   "huggingface_hub",
# ]
# ///
"""LoRA SFT of stock Qwen3.5-4B on CubicWave verified sand3d programs (v2), run on HF Jobs.

Changes vs hf_train_sand3d.py (v1, eval_loss 0.628 / 84.3% tok acc / 1.25 epochs):
  - base: stock Qwen/Qwen3.5-4B instead of an abliterated Claude-Opus reasoning-distilled merge
  - data: pifreak/cubicwave-sand3d-c12-v2 (dead `if __name__ == "__main__": s3d.export(...)` tails removed)
  - MAX_LEN 8192 so the 7 longest rows are no longer truncated mid-program
  - reports completion token accuracy overall and excluding numeric tokens

Launch (from repo root):
  hf jobs uv run --flavor a100-large --timeout 4h --secrets HF_TOKEN tools/hf_train_sand3d_v2.py
Smoke test (5 steps):
  hf jobs uv run --flavor a100-large --timeout 30m --secrets HF_TOKEN -e SMOKE=1 tools/hf_train_sand3d_v2.py
"""
import json
import os
import re

import torch
from datasets import load_dataset
from huggingface_hub import HfApi
from peft import LoraConfig
from transformers import AutoTokenizer
from trl import SFTConfig, SFTTrainer

BASE = os.environ.get("BASE", "Qwen/Qwen3.5-4B")
DATA = os.environ.get("DATA", "pifreak/cubicwave-sand3d-c12-v2")
OUT = os.environ.get("OUT", "pifreak/sand3d-c12-qwen3.5-4b-e3-stock")
SMOKE = os.environ.get("SMOKE") == "1"
MAX_LEN = int(os.environ.get("MAX_LEN", "8192"))
EPOCHS = float(os.environ.get("EPOCHS", "3"))

tok = AutoTokenizer.from_pretrained(BASE)
ds = load_dataset(DATA, data_files={"train": "data/train.jsonl", "validation": "data/valid.jsonl"})


def to_prompt_completion(row):
    m = row["messages"]
    return {"prompt": m[:-1], "completion": m[-1:]}


ds = ds.map(to_prompt_completion, remove_columns=["messages"])

lens = sorted(
    len(tok(tok.apply_chat_template(r["prompt"] + r["completion"], tokenize=False)).input_ids)
    for r in ds["train"]
)
n = len(lens)
print(json.dumps({"base": BASE, "data": DATA, "train_rows": n, "tok_median": lens[n // 2], "tok_p95": lens[int(n * 0.95)],
                  "tok_max": lens[-1], "over_max_len": sum(x > MAX_LEN for x in lens)}), flush=True)


def load_model():
    kw = dict(dtype=torch.bfloat16, attn_implementation="sdpa")
    try:
        from transformers import AutoModelForCausalLM
        return AutoModelForCausalLM.from_pretrained(BASE, **kw)
    except Exception as e:  # multimodal-only checkpoint class
        print("CausalLM load failed, falling back to ImageTextToText:", str(e)[:300], flush=True)
        from transformers import AutoModelForImageTextToText
        return AutoModelForImageTextToText.from_pretrained(BASE, **kw)


model = load_model()
print("model class:", type(model).__name__, flush=True)

peft_cfg = LoraConfig(
    r=32, lora_alpha=64, lora_dropout=0.05, bias="none", task_type="CAUSAL_LM",
    target_modules="all-linear",
    exclude_modules=r".*(visual|vision|mm_projector|merger).*",
)

cfg = SFTConfig(
    output_dir="/tmp/out",
    max_length=MAX_LEN,
    num_train_epochs=EPOCHS,
    max_steps=5 if SMOKE else -1,
    per_device_train_batch_size=4,
    gradient_accumulation_steps=2,
    learning_rate=1e-4,
    lr_scheduler_type="cosine",
    warmup_steps=10,
    bf16=True,
    gradient_checkpointing=True,
    logging_steps=5,
    eval_strategy="steps",
    eval_steps=5 if SMOKE else 40,
    save_strategy="no",
    report_to="none",
    completion_only_loss=True,
)

trainer = SFTTrainer(model=model, args=cfg, train_dataset=ds["train"], eval_dataset=ds["validation"],
                     processing_class=tok, peft_config=peft_cfg)
trainer.train()
metrics = trainer.evaluate()
print("final eval:", json.dumps(metrics), flush=True)


@torch.no_grad()
def completion_token_accuracy() -> dict:
    """Share of completion tokens the model gets exactly right, overall and excluding numeric tokens."""
    vocab = len(tok)
    toks = tok.convert_ids_to_tokens(list(range(vocab)))
    numeric_ids = {i for i, t in enumerate(toks) if re.fullmatch(r"[\sĠ\u2581]*\d+(\.\d+)?", t or "")}
    hit = tot = hit_nn = tot_nn = 0
    model.eval()
    for batch in trainer.get_eval_dataloader():
        labels = batch["labels"]
        out = model(input_ids=batch["input_ids"], attention_mask=batch["attention_mask"])
        logits = out.logits[:, :-1, :]
        labels = labels[:, 1:]
        for s in range(0, logits.shape[1], 512):
            lg = logits[:, s:s + 512].float().argmax(-1)
            lb = labels[:, s:s + 512]
            mask = lb != -100
            eq = (lg == lb) & mask
            is_num = torch.zeros_like(mask)
            for i in numeric_ids:
                is_num |= lb == i
            hit += eq.sum().item(); tot += mask.sum().item()
            hit_nn += (eq & ~is_num).sum().item(); tot_nn += (mask & ~is_num).sum().item()
    return {"tok_acc": round(hit / max(tot, 1), 4), "tok_acc_nonnumeric": round(hit_nn / max(tot_nn, 1), 4),
            "numeric_share": round(1 - tot_nn / max(tot, 1), 4), "completion_tokens": tot}


acc = completion_token_accuracy()
print("completion token accuracy:", json.dumps(acc), flush=True)

if SMOKE:
    print("SMOKE OK", flush=True)
    raise SystemExit(0)

api = HfApi()
summary = f"LoRA r32 on {BASE}, {EPOCHS} epochs, eval_loss {metrics.get('eval_loss'):.4f}, tok_acc {acc['tok_acc']}"
api.create_repo(OUT + "-lora", private=True, exist_ok=True)
trainer.model.save_pretrained("/tmp/lora")
tok.save_pretrained("/tmp/lora")
api.upload_folder(repo_id=OUT + "-lora", folder_path="/tmp/lora", commit_message=summary)

merged = trainer.model.merge_and_unload()
merged.save_pretrained("/tmp/merged", safe_serialization=True)
tok.save_pretrained("/tmp/merged")
api.create_repo(OUT, private=True, exist_ok=True)
api.upload_folder(repo_id=OUT, folder_path="/tmp/merged", commit_message="merged bf16: " + summary)
print("PUSHED", OUT, OUT + "-lora", flush=True)
