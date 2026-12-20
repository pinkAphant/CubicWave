# CubicWave Data & Folder Map (Updated 2026-12-18)

Quick reference for what lives where and which data is actually clean.

## Folder layout (the short version)

| Path | What it is |
|---|---|
| `sand3d/` | Procedural Python -> Khronos-valid `.glb` toolkit. Hand/verified programs are in `sand3d/programs/` (576 `.py`, 494 registered in `sand3d/queue.json`). Build gate: `python sand3d/build_and_check.py --only <id>`. |
| `out_sand3d/` | Built `.glb` outputs for the `sand3d/` kit (525 files). |
| `tools/` | Training, scoring, reward, generation runners (`run_wishlist.py`, `retry_wishlist.py`, `rescore_fixed.py`, `build_v7_rows.py`, `sand3d_app.py`, `build_*_dataset.py`). |
| `docs/metropolis-work-orders/` | Source prompt queues (work orders). See below. |
| `LoRAs/sand3d_mlx/data_v6/` | **Actual training dataset for the local v6 SFT model** (`Qwen/Qwen4-35B-A3B` SFT-only). |
| `LoRAs/sand3d_mlx/data_v5/`, `LoRAs/sand3d_mlx_v1_backup/` | Older superseded text-model datasets. |
| `LoRAs/round1`, `round2`, `round2_curated`, `style_refs`, `kolmo_character_bases`, `Kolmogorov-LoRA/` | Image-model (Kolmogorov) LoRAs + reference images. **Not** text-model training data despite the `LoRAs/` name. |
| `renders/wishlist_run/` | First-pass generation results, accepted programs, strict rescore, v7 SFT rows. |
| `renders/wishlist_retry/` | Diagnostic-repair pass attempts/accepted programs/rescore. |
| `renders/bench_v6/` | 50-item held-out benchmark, paired `sft-only` vs `sft-grpo25` results. |
| `renders/app_gallery/` | Studio UI (`tools/sand3d_app.py`) generations + votes. |
| `out_sand3d_hf/` | Earlier generated program library: 1,335 `.py`, 1,202 `.glb`, 1,339 receipts, 58 in `failed_for_hero_queue.jsonl` (133 `.py` have no `.glb` -> failed/pending). Covers 1,099/1,147 of the master queue + 145 of the mega queue. |
| `out_sand3d_mashup/` | Mashup image/reference batches (RuneScape/Rust/Fallout/Vice Driver/Long Drive/Unmade Wishlist) used as data sources in v6. |
| `delivery/`, `out/`, `preview/`, `riff/`, `tests/`, `prompts/` | Older kit/image-factory/delivery artifacts and prompt contracts. |
| `.venv-sand3d/` | Blender (`bpy`) + scorer environment used by `build_and_check.py` / reward subprocess. |
| `.venv-train-cu128/` | Torch/Transformers/PEFT/TRL environment for training/inference scripts. |
| `D:\AI\` (outside repo) | Local GGUF weights (`D:\AI\gguf`), `llama-server.exe`, tokenizer, caches, runtime logs. |

## Prompt queues (`docs/metropolis-work-orders/`)

| Queue | Rows | Status |
|---|---:|---|
| `master_queue.jsonl` (+ `01-*`..`05-*`) | 1,147 | Curated 5-catalog work orders, 24 categories, 376 articulated, exact schema, 0 overlap with hand programs. 1,099 already have `out_sand3d_hf` programs. |
| `mega_wishlist_queue.jsonl` | 4,099 | Main wishlist. 10 themed parts (3,599 rows: holidays, parties, vehicles, RPG, wasteland, cozy, festivals...) + urban packs (shenmue 100, vice city 100, rooftop 100, rust 200). 94 categories; all have dims/tri_budget; 293 articulated. |
| `monster_truck_100.jsonl` | 100 | **Orphaned**: not in mega/master and 0 generated programs. |
| `shenmue_city_100`, `vice_city_c12_100`, `rooftop_props_100`, `rust_c12_skins_100/200` | 100 each | Subsets already inside `mega_wishlist_queue.jsonl`. |
| `world_furnish_c12_pack.jsonl` | -- | **Missing on disk and absent from git history** even though `HANDOFF.md` / `retry_wishlist.py --world-furnish` reference it. Its 360 `wf_*` IDs are inside the mega queue, so normal retry runs still cover them (do not use `--world-furnish`). |

Prompt quality: the queue rows are consistently structured (exact dims, material presets, tri budget, joints) and are reasonable prompts. The *generated results* are the weak link, not the queue schema.

## Training dataset: `LoRAs/sand3d_mlx/data_v6/`

| File | Rows | Unique IDs / programs | Notes |
|---|---:|---:|---|
| `stage1_train.jsonl` | 1,816 | 1,816 | Stage-1 from `sand3d-articraft` (1,335), `sand3d-simready` (279), `sand3d-nature` (297); 1,400 jointed. |
| `stage1_valid.jsonl` | 95 | 95 | No ID overlap with train. |
| `stage2_train.jsonl` | 10,707 | **2,533** | **4.2x inflated**: same programs appear in multiple prompt templates + 5,066 single-turn repair rows. 2,910 clean unique programs; sources: `metropolis_7b_auto` 905, `cubicwave_inlined` 459, `metropolis_hero_gemini` 268, `metropolis_verified` 81, mashup batches ~985, others. |
| `stage2_valid.jsonl` | 477 | 232 | No ID overlap with train. |
| `stage2_test.jsonl` | 298 | 145 | No ID overlap with train. |
| `grpo_prompts_v6.jsonl` | 2,933 | 2,933 | Points/prompts for the discarded GRPO stage (GRPO was p = 0.87, no gain). |

Verdict: clean, positive-prose, no synthetic slop per its receipt (`receipt.json`), split-clean by piece ID, but **do not quote 10,707 as 10,707 independent examples** -- it is 2,533 programs with template/repair augmentation. Some stage-2 sources are model-generated (`7b-auto`/`hero_gemini`) but were reward/verified filtered.

## Generated / wishlist data quality

First pass over mega queue (`renders/wishlist_run/`):

- 4,099 queue IDs = 145 already present in `out_sand3d_hf` + **3,954 generated** (`results.jsonl`). Generation pass is **complete**.
- Old v6 scorer: mean reward 0.830, **2,762 / 3,954 (70%) >= 0.85**, 149 crashes (score 0).
- Strict v7 rescore of those 2,762 (`rescore/fixed_scores.jsonl`: strict zero-z-fight + connectivity + >= 0.85):
  - **768 / 2,762 strict pass (27.8%)**
  - **401 / 2,762 also <= 5% bbox error (14.5%)**
- So most "accepted" files are not actually clean by the strict v7 gate. Weak categories: `shenmue_city` 8% strict, `carnival_fair` 13%, `vehicles` 14%, `seasonal_valentine` 17%, `cozy_garden` 18%, `rust_c12_skin` 19%. Doors/windows/mirrors were the known weak spots.

Repair pass (`renders/wishlist_retry/`, diagnostic single-turn repairs with reward reasons fed back):

- 3,186 items failed strict first-pass; **2,476 attempted**, **702 rescued** (all 702 strict-pass and >= 0.85), of which **355 also <= 5% bbox error**.
- Unresolved after those runs: **2,484** = 1,774 tried 3x and still failed + 710 never attempted (includes 267 of 274 unresolved `wf_*` items).
- Combined clean pool: **756 unique clean programs** (401 first-pass + 355 rescues; no overlap, none in the 50-item bench) = **18.4% of the 4,099 queue**, **19.1% of the 3,954 generated**.
- `renders/wishlist_run/rescore/v7_sft/stage2_train_wishlist_v7.jsonl` now holds **1,521 rows = 756 programs x 2 prompt templates + 3 opening refs x 3 templates** (rebuilt 2026-12-18 with `build_v7_rows.py --also renders/wishlist_retry --max-box-error 0.05`). Before this rebuild it only had 442 programs / 893 rows and was missing 314 clean rescues.
- Bench (`renders/bench_v6/`, 50 held-out items): SFT-only mean reward 0.744 vs SFT+GRPO25 0.738 -> GRPO dropped; this is the held-out set to use before trusting any new fine-tune.

## What "finished" means / how to resume

- `tools/run_wishlist.py` over the mega queue: **done** (all 4,099 accounted for).
- `tools/retry_wishlist.py`: **not done**. Resume the remaining 710 never-attempted with `--skip-attempted`; the 1,774 failed items need a fresh multi-try run (omit `--skip-attempted`) if you want to re-roll them.
- After the retry pass adds files, rerun:
  `python tools/build_v7_rows.py --also renders/wishlist_retry --max-box-error 0.05`
  to fold new rescues into `stage2_train_wishlist_v7.jsonl`.
- Local server (2026-12-18): `llama-server.exe` on `http://127.0.0.1:8080` with `D:\AI\gguf\sand3d-v6-qwen4-sft-only-Q4_K_M.gguf`, `--lazy-mode on` (~19-21 GB RAM, ~5.9 GB VRAM; logs `D:\AI\llama_server.log` / `.err`). Health check: `http://127.0.0.1:8080/health`.
- Runtime logs for the repair batch: `D:\AI\wishlist_retry_rest2.log` / `.err`.
