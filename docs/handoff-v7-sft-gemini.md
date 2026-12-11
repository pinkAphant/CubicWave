# Handoff: launch sand3d v7 SFT (one command, then stop)

For: a Gemini session with very little budget left. Run ONE command, report the job ID, stop.

## What this is
- v7 = same recipe as the shipped v6 SFT (`--stage b --adapt-experts`, 1 epoch per stage, no GRPO),
  plus 1,173 new verified programs from the wishlist run: of 2,762 accepted programs, 1,595 pass the fixed scorer (rescored Dec 11), and 422 of those are dropped because the build misses the target box by >20% on an axis.
- The 1,173 rows passed the fixed scorer (connectivity + wafer gates, z-fight as a 0.03 note).
  List: `renders/wishlist_run/rescore/v7_keep_ids.txt`. Rows: `renders/wishlist_run/rescore/v7_sft/stage2_train_wishlist_v7.jsonl`.
- None of the 1,173 are in the 50-item held-out bench (checked). Rebuild with `python tools/rescore_fixed.py` then `python tools/build_v7_rows.py --max-box-error 0.2`.
- Output goes to a NEW repo `pifreak/sand3d-khr-qwen4-35b-a3b-v7-sft-lora` (private). v6 is not touched.
- Cost: h200 at $5/hr. v6 SFT took ~40 min; v7 has ~11% more stage-2 rows, so expect ~45 min (~$4). Hard cap: 2h timeout = $10 max.

## The one command (PowerShell, on the Windows box)
```powershell
cd D:\CubicWave; git pull
hf jobs uv run --python 3.13 --flavor h200 --timeout 2h --detach --secrets HF_TOKEN --name sand3d-v7-qwen4-sft -v hf://models/Qwen/Qwen4-35B-A3B:/model -v .\renders\wishlist_run\rescore\v7_sft:/inputs tools/hf_train_sand3d_v6_rlvr.py -- --stage b --base /model --adapt-experts --sft-only --s1-epochs 1.0 --s2-epochs 1.0 --extra-s2 /inputs/stage2_train_wishlist_v7.jsonl --out pifreak/sand3d-khr-qwen4-35b-a3b-v7
```
Optional, free: run the same line with `--dry-run` in place of `--detach` first to see the resolved config.

## Done when
- The command prints a job ID. Report it and stop.
- The owner checks later with `hf jobs logs <id>`. The log line to look for is
  `[v7] appended 1173 extra stage-2 rows`.

## Do NOT
- Do not change `--out` (the default would overwrite v6).
- Do not add `--grpo-steps`. GRPO gave no gain in v6 (p = 0.87).
- Do not edit code. Do not push.
