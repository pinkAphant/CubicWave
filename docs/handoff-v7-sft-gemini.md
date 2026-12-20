# Handoff: Launch sand3d v7 SFT (Updated 2026-12-20)

> **Already done:** the v7 rows file `renders/wishlist_run/rescore/v7_sft/stage2_train_wishlist_v7.jsonl` (1,705 rows) is built and committed (`c56045a`). Do not rebuild it. The four commands below are the whole launch.

## What This Is
- **v7 SFT** uses the proven v6 SFT-only recipe (`--stage b --adapt-experts --sft-only`, 1 epoch per stage, **no GRPO**, which gave no gain in v6 at `p = 0.87`).
- **Stage 2 is screened (Dec 20).** The hub `pifreak/cubicwave-sand3d-v6` `data/stage2_train.jsonl` (10,707 rows) was built Dec 7, before the Dec 9 connectivity fix (`4de33e6`). 5,066 of its rows are synthetic repair rows from `tools/build_v6_dataset.py:591-644`: they name invented diagnostics and answer with the unchanged program. The v7 run no longer trains on that file as is:
  - `tools/rescore_v6_stage2.py` scores every v6 Stage-2 program once with the same bpy worker and scorer as `tools/rescore_fixed.py`.
  - `tools/build_v7_screened_s2.py` keeps only programs that pass (reward >= 0.85, no zfight / floating island / disconnected / wafer, box error <= 5%), at most 2 rows each (the full-spec row and the terse row), drops the repair and work-order rows, the bench ids and v6 ids that v7 also has, then appends the 1,705 v7 rows.
  - The trainer's `--s2-file` uses that file **instead of** the hub `stage2_train.jsonl`. Stage 1 (1,816 rows) and `stage2_valid` still come from the hub.
- With `--sft-only` the adapter is uploaded once, to `pifreak/sand3d-khr-qwen4-35b-a3b-v7-sft-lora` (the duplicate `-lora` upload is skipped).
- Local `huggingface_hub >= 1.8.0` is required so `-v .\renders\...:/inputs` syncs the local folder to the job container.
- Cost: H200 at `$5/hr`. Measured on Dec 7 (`sand3d-v6-qwen4-full-v2`) and Dec 13 (`sand3d-v7-qwen4-sft`): boot + model load ~9 min, stage 1 24.1-25.8 min, stage 2 7.38-7.49 s per 8-row step with evals, final eval + upload ~4 min. `build_v7_screened_s2.py` prints the exact steps and minutes for the file it builds. The most it can be: every one of the 2,533 v6 train programs passes, 2 rows each + 1,705 v7 rows = 6,771 rows = 847 steps = about 145 min, about $12. `--timeout 170m` covers that with 15% to spare, so the run can't cost more than $14.17.

## Commands, in order (PowerShell on Windows 11, `D:\CubicWave`, 4070S box)
```powershell
cd D:\CubicWave; git pull origin main
pip install -U "huggingface_hub>=1.8.0"

# 1. Get the v6 Stage-2 file (public dataset, free)
hf download pifreak/cubicwave-sand3d-v6 data/stage2_train.jsonl --repo-type dataset --local-dir data_v6_hub

# 2. Score every v6 Stage-2 program on this PC (bpy from .venv-sand3d; resumes if stopped)
python tools\rescore_v6_stage2.py --data data_v6_hub\data\stage2_train.jsonl --workers 6

# 3. Build the screened Stage-2 file (prints rows, steps, minutes and cost)
python tools\build_v7_screened_s2.py --data data_v6_hub\data\stage2_train.jsonl

# 4. Launch on HF (this is the only step that costs money)
hf jobs uv run --python 3.13 --flavor h200 --timeout 170m --detach --secrets HF_TOKEN --name sand3d-v7-qwen4-sft -v hf://models/Qwen/Qwen4-35B-A3B:/model -v .\renders\v7_s2:/inputs tools/hf_train_sand3d_v6_rlvr.py -- --stage b --base /model --adapt-experts --sft-only --s1-epochs 1.0 --s2-epochs 1.0 --s2-file /inputs/stage2_train_v7_screened.jsonl --out pifreak/sand3d-khr-qwen4-35b-a3b-v7
```
Check before step 4: `renders\v6_screen\report.json` shows `"scored"` equal to `"programs"`, and `renders\v7_s2\build_report.json` shows `"dropped_unscored": 0` (or no such key). If step 2 was stopped, run it again; it only scores what is missing.

## Do NOT
- Do not change `--out` (never overwrite v6).
- Do not add `--grpo-steps` (GRPO gave no gain in v6, `p = 0.87`).
- Do not use `--extra-s2` for this run: it appends to the unscreened hub `stage2_train.jsonl`.
