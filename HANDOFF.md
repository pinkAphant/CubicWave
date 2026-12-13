# CubicWave v7 Clean-Up & Data-Prep Handoff

You are on `D:\CubicWave` (Windows 11, RTX 4070 Super 12GB). Pull `origin/main` (includes `bb155fe`: `tools/apply_v7_clean_patch.py`) and execute the v7 clean-up & data-prep pipeline:

1. **Pull & Patch**
   - Run `git pull origin main` and `python tools/apply_v7_clean_patch.py`.
   - Verify the JSON summary shows:
     - strict zfight Stage-3 gate active
     - `_geom_problems` tuple return parity
     - `huggingface_hub >= 1.8.0` (upgrade if needed).

2. **Strict Zero-Zfight Rescore**
   - Run `python tools/rescore_fixed.py` over `renders/wishlist_run` to produce strict zero-zfight scores.

3. **Error-Guided Diagnostic Repairs**
   - Run `python tools/retry_wishlist.py` against the local `llama.cpp` server (`http://127.0.0.1:8080`), starting with `--only-openings` first, then the remaining failing queue.

4. **Build v7 Stage-2 SFT Dataset**
   - Run `python tools/build_v7_rows.py --also renders/wishlist_retry --max-box-error 0.05`.
   - Report the final clean unique program count and total v7 Stage-2 SFT rows.

Keep everything in affirmative coordinates, report any blocker immediately, and leave the final `stage2_train_wishlist_v7.jsonl` ready for Stage-2 SFT.
