# Handoff: Launch sand3d v7 SFT (Updated 2026-12-13)

> **Prerequisites First:** Run the strict zero-Z-fight clean-up and data-prep sequence in [HANDOFF.md](../HANDOFF.md) (`apply_v7_clean_patch.py` → `rescore_fixed.py` → local 4070S `retry_wishlist.py` → `build_v7_rows.py --max-box-error 0.05`) BEFORE launching the H200 SFT job. Kimi Vivace is retired; all pre-SFT repairs run 100% locally on `http://127.0.0.1:8080`.

## What This Is
- **v7 SFT** uses the exact proven v6 SFT-only recipe (`--stage b --adapt-experts --sft-only`, 1 epoch per stage, **no GRPO** — GRPO was discarded at `p = 0.87`), adding strictly zero-Z-fight, `<= 5%` box-error programs (`renders/wishlist_run/rescore/v7_sft/stage2_train_wishlist_v7.jsonl`) plus the 3 verified opening reference programs in paired studio + batch prompt formats.
- `build_v7_rows.py` verifies `0` overlap against the 50-item held-out `bench_v6` set.
- Output goes to a NEW private repo `pifreak/sand3d-khr-qwen4-35b-a3b-v7` (v6 is untouched).
- Local `huggingface_hub >= 1.8.0` is required so `-v .\renders\...:/inputs` syncs the local folder to the job container.
- Cost: H200 at `$5/hr`. Measured Dec 13 (job `sand3d-v7-qwen4-sft`): load + stage 1 ~30 min, stage 2 ~7.25 s/step (~1,490 tok/s). With the 1,705-row v7 file: ~224 min, ~$18.70 expected; hard cap `--timeout 240m` = `$20.00` max. The old `--timeout 2h` died at step 713/1442 of stage 2.

## Launch Command (PowerShell on Windows 11, `D:\CubicWave`)
```powershell
cd D:\CubicWave; git pull origin main
pip install -U "huggingface_hub>=1.8.0"
hf jobs uv run --python 3.13 --flavor h200 --timeout 240m --detach --secrets HF_TOKEN --name sand3d-v7-qwen4-sft -v hf://models/Qwen/Qwen4-35B-A3B:/model -v .\renders\wishlist_run\rescore\v7_sft:/inputs tools/hf_train_sand3d_v6_rlvr.py -- --stage b --base /model --adapt-experts --sft-only --s1-epochs 1.0 --s2-epochs 1.0 --extra-s2 /inputs/stage2_train_wishlist_v7.jsonl --out pifreak/sand3d-khr-qwen4-35b-a3b-v7
```
Optional free dry-run check: replace `--detach` with `--dry-run` first.

## Do NOT
- Do not change `--out` (never overwrite v6).
- Do not add `--grpo-steps` (GRPO gave no gain in v6, `p = 0.87`).
- Do not train on pre-patch `zfight` rows; always build `stage2_train_wishlist_v7.jsonl` via `tools/build_v7_rows.py --max-box-error 0.05`.
