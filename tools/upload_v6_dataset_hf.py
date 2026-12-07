#!/usr/bin/env python3
"""Upload compiler-verified `LoRAs/sand3d_mlx/data_v6/` + RLVR verifier bundle
to private Hugging Face dataset repo `pifreak/cubicwave-sand3d-v6`.

Usage:
  .venv-sand3d\\Scripts\\python.exe tools/upload_v6_dataset_hf.py
"""
from __future__ import annotations

import argparse
import os
import shutil
import tempfile
from pathlib import Path

os.environ.setdefault("HF_HUB_ENABLE_HF_TRANSFER", "1")

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "LoRAs" / "sand3d_mlx" / "data_v6"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", default="pifreak/cubicwave-sand3d-v6")
    args = ap.parse_args()

    from huggingface_hub import HfApi

    required = [
        "stage1_train.jsonl",
        "stage1_valid.jsonl",
        "stage2_train.jsonl",
        "stage2_valid.jsonl",
        "stage2_test.jsonl",
        "grpo_prompts_v6.jsonl",
        "receipt.json",
    ]
    for fname in required:
        if not (DATA_DIR / fname).is_file():
            raise SystemExit(f"Missing {DATA_DIR / fname} — run tools/build_v6_dataset.py first.")

    api = HfApi()
    who = api.whoami()
    print(f"[v6-upload] Authenticated as: {who.get('name')}", flush=True)
    api.create_repo(args.repo, repo_type="dataset", private=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as td_s:
        stage = Path(td_s)
        (stage / "data").mkdir(parents=True, exist_ok=True)
        (stage / "bundle").mkdir(parents=True, exist_ok=True)

        for fname in required + ["samples_for_audit.json"]:
            src = DATA_DIR / fname
            if src.is_file():
                shutil.copy2(src, stage / "data" / fname)

        for b_src in (
            ROOT / "tools" / "grpo_reward_v6.py",
            ROOT / "sand3d" / "export_khr.py",
            ROOT / "sand3d" / "verify_kit.py",
        ):
            if b_src.is_file():
                shutil.copy2(b_src, stage / "bundle" / b_src.name)

        api.upload_folder(
            repo_id=args.repo,
            repo_type="dataset",
            folder_path=str(stage),
            commit_message="Upload compiler-verified multi-teacher data_v6 + RLVR bundle",
        )

    print(f"[v6-upload] Uploaded private dataset: https://huggingface.co/datasets/{args.repo}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
