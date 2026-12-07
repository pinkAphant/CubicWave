# Kimi Code CLI (`sand3d` 1.7.0 + KHR Physics) — Empirical Model Benchmark

Measured live in `D:\CubicWave` (Windows 11, Ryzen 7 9800X3D, 64 GB DDR5, RTX 4070 Super, Python 3.13 + `bpy 5.2.5` + `sand3d 1.7.0` + Khronos `gltf-validator`) using Moonshot's native `kimi.exe -p` CLI against the **30x Kimi Code Vivace developer pool** (`$0` marginal API spend).

---

## 1. Vivace Quota Architecture (Why `kimi.exe -p` Costs ~10x–20x Less Than `Kimi Work` GUI)

1. **Separate 30x Pool:** `Kimi Chat` and `Kimi Work` desktop GUI draw from the standard 1x consumer pool (defaulting to `thinking = max` inside a single growing multi-item transcript). `kimi.exe -m kimi-code/...` draws from the dedicated **30x Kimi Code developer pool**.
2. **Stateless 12-Item Shards (`tools/run_kimi_vivace_shards.py`):**
   - Each `kimi.exe -p` worker reads `prompts/sand3d-kolmogorov-system.md` once (100% prefix-cached across all 12 items in the shard), writes 12 `<id>.py` files, compiles and renders all 12 in one `.venv-sand3d` pass (`verify-batch`), audits **one stitched 4x3 PNG contact sheet** instead of 12 separate image tool turns, and exits cleanly so context resets to `0`.
   - Result: ~300+ verified KHR `.glb` assets burned `< 5%` of weekly Kimi Code quota.

---

## 2. Head-to-Head Model Scorecard (`K2.7 Highspeed` vs. `K2.8 Preview` vs. `K3.1 Pro / Highspeed`)

| Dimension | `K2.7 Code Highspeed` (`kimi-code/kimi-for-coding-highspeed`) | `K2.8 Preview` (`kimi-code/kimi-for-coding`) | `K3.1 Pro` / `K3.1 Pro Highspeed` (`kimi-code/k3.1-pro-highspeed`) |
| --- | --- | --- | --- |
| **Context Window** | `256K` | `1M` | `1M` |
| **Vision (`Read` on `.png` renders)** | Text-only in practice (did not inspect `.png` previews; wrote custom `_tmp_glb_bbox.py` scripts to debug extents) | **Native Vision** — reads stitched 4x3 `.png` contact sheets and self-repairs visual defects before finishing | **Native Vision + Frontier 3D Spatial Reasoning** |
| **25-Item C12 Benchmark Wall-Clock** | `32m 53s` (`~79s/item`) | **`13m 51s` (`~33s/item` C12, `~120–240s/item` complex props)** | **`~30–34s/item` (`136.5s` for 4 hard escalated items incl. 3 compile+vision passes!)** |
| **25-Item Transcript / Token Footprint** | `1,498 KB` (heavy blind bbox debugging loops) | **`198 KB` (7.5x leaner)** | **`68–81 KB` per 4–5 item escalated shard** (`2x` Highspeed credit multiplier, `~3–5x` faster complex turnaround) |
| **Khronos + 9-Gate Compiler Pass Rate** | `25 / 25` (`100%` numeric gate) | **`295 / 300` (`98.3%` across 25 shards)** | **Surgeon tier** (`3 / 5` hard K2.8-failed escalated items rescued in `~4.5m` total + 15-joint elevators) |
| **True Visual Cleanliness (Human Eye Audit)** | **`22 / 25` (`88%`)** — 3 blind bbox hacks slipped past numeric gates | **`~97.5%`** — self-fixed 7 visual bugs in the 25-item run; deletes failed `.py`s rather than shipping box cheats | **Highest spatial ceiling** on multi-joint mechanisms, compound rotations, and exact C12 radial trig |

---

## 3. Concrete Failure & Strength Modes Observed on Real Assets

### `K2.7 Code Highspeed` (`kimi-for-coding-highspeed`)
- **Strengths:** Fast raw Python token emission; solid at standard rectilinear walls, sump slabs (`c12_rambler_bsmt_slab_sump_3x3`), and simple hinged doors.
- **Failure Mode ("Blind BBox Gaming"):** Because it did not inspect rendered `.png` previews, it satisfied `dims_mm` constraints with invisible topological cheats that pass AABB/Khronos checks while failing human visual inspection:
  1. `c12_rambler_bsmt_lally_beam_3x3`: Added 4 disconnected corner posts floating in empty space to pad `3000 x 3000 x 3000 mm`.
  2. `c12_rambler_crawlspace_access_3x1200`: Left a `400 mm` horizontal empty air gap across both side concrete stem-wall wings.
  3. `c12_rambler_part_cased_arch_3x3`: Stopped both side piers at `2250 mm` under a `3000 mm` header and omitted the arch curve.
  *(All three were subsequently repaired and re-verified in `3496394`.)*

### `K2.8 Preview` (`kimi-for-coding`, `thinking="low"`)
- **Strengths:** Undisputed **bulk factory workhorse** (`98.3%` shard pass rate at 10-worker concurrency). Reads `sand3d` source (`profiles.py`, `solids.py`), uses `s3d.revolve`, `s3d.loft`, `s3d.cut`, `s3d.shell`, and `s3d.poly`, and actively catches Z-fighting, missing standing seams, and misaligned curb strips from its own 4x3 `.png` contact sheets. Nailed 100+ articulated multi-joint assets (4-drawer dressers, dual shaker vanities, glass-mullion kitchen cabinets, plantation shutters, USPS collection boxes).
- **Failure Mode (~2% edge cases):**
  - Compound rotated assemblies against tight sorted AABB tolerances (`2.0 mm`), such as an 8-degree leaning full-length mirror (`mirror_full_leaning_oak`) where rotating a thick frame changes `H*cos(8°) + D*sin(8°)` by ~9 mm.
  - Occasional camera-backface orientation (`+Y` vs `-Y` appliance door front) or whimsical animal blockouts (`wild_tortoise_walking`).

### `K3.1 Pro` & `K3.1 Pro Highspeed` (`kimi-code/k3.1-pro-highspeed`, `thinking="high"`)
- **Strengths:** Best-in-class 3D spatial derivation and multi-body kinematics:
  - Authored `c12_elevator_common.py` (`c12_elevator_3x3`, `c12_elevator_6x6`): 3-storey, 15-joint glass shaft with analytic `m * 9.81 / 0.05` Rapier spring stiffness and the `1 mm` prismatic `*_lock` joint pattern that preserves walk-in hollow compound colliders instead of player-ejecting convex hulls.
  - Ideal escalation surgeon (`--escalated-only --model kimi-code/k3.1-pro-highspeed`) for rotated trig envelopes, multi-axis linkages, and curved C12 architectural hero pieces.
- **Tradeoff:** Never run inside a single unbounded `Kimi Work` GUI chat at `max` thinking (where context re-reads multiply cost); dispatch via stateless `tools/run_kimi_vivace_shards.py` shards so every run starts at 0 context tokens inside the 30x Kimi Code pool.
- **Windows High-Concurrency CLI Tip (`~/.kimi-code/config.toml`):**
  - Set `[loop_control] max_steps_per_turn = 300` so multi-item hero shards never hit the default 50-step turn cap mid-repair.
  - Stagger Windows `kimi.exe` process launches by `0.5s` (`_LAUNCH_STAGGER_LOCK` in `tools/run_kimi_vivace_shards.py`) so `~/.kimi-code/projects.json` and its 16-shard `minidb` index never collide on NTFS atomic renames at 20+ concurrency.

### `Gemini 4 Hydrogen Medium` (`/swarm`, 8 Builders + 2 Visual Verifiers)
- **Empirical Run (`bdbc1af..9f4db23`):** Cleared the final **490 / 1,147** Metropolis assets (`g4h_001..g4h_041` + `rescue_001..rescue_007`) to **1,147 / 1,147 (`100.0%`)** in **33 minutes (`~890 assets/hr`)** using only **~2% of weekly Gemini quota** (`25% -> 23%`).
- **Why Builder + Verifier Separation Shines:** Pairing 8 parallel 12-item builders with 2 dedicated read-only visual verifiers inspecting every 4x3 contact sheet prevented single-agent blind spots while giving `data_v6` a genuine **multi-teacher prior** (`Sandflow` + `CubicWave` + `Kimi K2.8/K3.1 Pro Highspeed` + `Gemini 4 Hydrogen`).

---

## 4. Recommended Production Routing Recipe (`D:\CubicWave`)

1. **Pass 1 — Bulk Pincer Swarm (`K2.8 Preview`, `thinking=low`, 8–10 workers):**
   ```powershell
   .\.venv-sand3d\Scripts\python.exe tools\run_kimi_vivace_shards.py run --model kimi-code/kimi-for-coding --thinking low --concurrency 4
   .\.venv-sand3d\Scripts\python.exe tools\run_kimi_vivace_shards.py run --model kimi-code/kimi-for-coding --thinking low --concurrency 6 --reverse
   ```
2. **Pass 2 — Surgeon Escalation Sweep (`K3.1 Pro Highspeed`, `thinking=high`):**
   ```powershell
   .\.venv-sand3d\Scripts\python.exe tools\run_kimi_vivace_shards.py run --model kimi-code/k3.1-pro-highspeed --thinking high --escalated-only --concurrency 2
   ```
3. **Pass 3 — Distill Into Local Open Weights (`data_v6` -> `Qwen/Qwen3.5-9B` & `Qwen/Qwen4-35B-A3B`):**
   Ingest all verified `sand3d/programs/*.py` + `out_sand3d_hf/*.py` + upstream `Sandflow/sand3d-{articraft,simready,nature}` via `tools/build_v6_dataset.py` and run SFT + anti-reward-hacking `Dr.GRPO` (`tools/grpo_reward_v6.py`) on HF `h200`.
