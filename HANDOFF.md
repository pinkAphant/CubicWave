# CubicWave v7 Clean-Up & Data-Prep Handoff (Updated 2026-12-13)

> **Compute Reality:** Kimi Vivace / Kimi Code is **spent and retired**. 100% of wishlist generation, world-furnish packs, and error-guided diagnostic repairs run locally on `D:\CubicWave` (Windows 11, RTX 4070 Super 12 GB + 64 GB RAM) against `http://127.0.0.1:8080` (`Qwen/Qwen4-35B-A3B` SFT-only GGUF, `$0` API cost).

Pull `origin/main` and execute the v7 clean-up & data-prep pipeline:

1. **Pull & Patch**
   - Run `git pull origin main` and `python tools/apply_v7_clean_patch.py`.
   - Verify the JSON summary shows:
     - strict `zfight` Stage-3 gate active
     - `_geom_problems` tuple return parity (`(problems, island_count)`)
     - `huggingface_hub >= 1.8.0` (upgrade via `pip install -U "huggingface_hub>=1.8.0"` if needed).

2. **Strict Zero-Z-Fight Rescore**
   - Run `python tools/rescore_fixed.py --workers 6` over `renders/wishlist_run` to produce strict zero-Z-fight scores (`renders/wishlist_run/rescore/fixed_scores.jsonl`).

3. **100%-Local Error-Guided Diagnostic Repairs (`:8080`)**
   - Run `python tools/retry_wishlist.py --server http://127.0.0.1:8080`, starting with `--only-openings` first, then the remaining failing queue (and `--world-furnish` to run **100%** of `docs/metropolis-work-orders/world_furnish_c12_pack.jsonl` locally with zero tier filtering).

4. **Build v7 Stage-2 SFT Dataset (SFT-only; GRPO discarded at `p = 0.87`)**
   - Run `python tools/build_v7_rows.py --also renders/wishlist_retry --max-box-error 0.05`.
   - Report the final clean unique program count (zero Z-fight, `<= 5%` box error) and total paired v7 Stage-2 SFT rows.

Keep everything in affirmative coordinates, report any blocker immediately, and leave `renders/wishlist_run/rescore/v7_sft/stage2_train_wishlist_v7.jsonl` ready for Stage-2 SFT.
