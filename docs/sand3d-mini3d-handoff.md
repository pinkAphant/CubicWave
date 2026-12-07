# Local Mini-3D (`sand3d` + MLX LoRA) — Adversarial Review & Handoff

Date: `2026-12-04`
Machine: Apple M1 Pro (32 GB unified memory, Metal GPU `Device(gpu, 0)`)

---

## 1. What Shipped & Verified

| Component | Path | Status |
|---|---|---|
| MLX runtime venv | `.venv-mini3d/` (`mlx 0.32.5`, `mlx-lm 0.32.2`, `duckdb 2.0.1`) | Verified (`Device(gpu, 0)`) |
| `sand3d` HF DuckDB fix | `.venv-sand3d/` (`duckdb 2.0.1` installed; `sand3d/hf_fetch.py` verified) | Verified |
| System prompt (`sand3d 1.7.0` exact sigs + House Rules) | `prompts/sand3d-kolmogorov-system.md` | Verified |
| Dataset + LoRA + Compiler-Gated Generator CLI | `tools/kolmogorov_mini3d.py` | Verified (`6/6` unit tests pass) |
| Physical honesty unit tests | `tools/test_kolmogorov_mini3d.py` | `6/6` PASS |
| SFT Dataset (`378` programs: `358` CubicWave + `20` Sandflow HF `f_score >= 0.92`) | `LoRAs/sand3d_mlx/data/{train,valid,test}.jsonl` (`341 / 22 / 15`) | Verified (`dataset_receipt.json`) |
| Zero-refusal 4B MLX LoRA adapter (`val_loss`: `1.053 -> 0.229` in 40 iters) | `LoRAs/sand3d_mlx/adapters/adapters.safetensors` (`sha256: ca25feb99fc56a3ece550e24438d797c1fa983daea4e10dde1958f88f23a05be`) | Verified (`training_receipt.json`) |

---

## 2. Adversarial Review (Zero Hiding)

### A. Adversarial Audit of Agent Behavior (My Mistakes This Session)

1. **Taught the 4B model `s3d.join` first, violating CubicWave House Rule #2:**
   - My first draft of `prompts/sand3d-kolmogorov-system.md` told the model to "unite" subparts. In `sand3d 1.7.0`, `s3d.join` drops per-part materials, rebases the frame origin, and throws `ValueError: 'x' was used up by join(...)` when reused. Fixed by switching prompt + repair hints to `s3d.assembly("id", *parts)`.
2. **Burned a training run (`task-168`) to Metal OOM before doing the vocab-logit math:**
   - `Qwen3.5-4B` has a `248,320`-token vocabulary. Running LoRA backprop at `max_seq_length=2560` and `num_layers=8` OOM'd Metal (`Insufficient Memory`) and spent `115.6s` per validation pass. Fixed by compacting the SFT training header (`LORA_SFT_SYSTEM`), setting `max_seq_length=1024`, `num_layers=4`, `val_batches=2`, cutting validation to `9.85s` with zero OOM. Still: two sequences (`1515` and `1264` tokens) truncated at `1024`; pre-filtering SFT rows to `<= 1024` tokens before training was skipped.
3. **Toggled `<think>` off on a `<think>`-distilled model, then turned it back on without `repetition_penalty`:**
   - Suppressing `<think>` degraded `sand3d` signature recall (`box()` missing `h`, `poly()` instead of `polygon()`). Re-enabling `<think>` at greedy/low-temp without `repetition_penalty` caused a 3,200-token constant-declaration loop. Fixed with `make_logits_processors(repetition_penalty=1.08, repetition_context_size=64)` + `top_p=0.9` + replacing (not stacking) failed turns.
4. **Regex bug in `strip_code_fences` wasted attempt 2 of `task-325`:**
   - `re.search` grabbed the first ```` ``` ```` fence in the reply, which was a quoted Python traceback the model echoed before its ```` ```python ```` block. Fixed to iterate `reversed(re.findall(...))` preferring blocks containing `def build(` or `import sand3d`, covered by `test_strip_code_fences_ignores_leading_traceback_fence`.
5. **Left stale `.glb` / `.png` on disk after failed compile checks (caught & fixed before handoff):**
   - Earlier `run_compile_check` exported `out_glb` before running physical gates and did not delete `out_glb` or prior `preview_png` when `ok=False`. At `11:46`, `out_sand3d_hf/hf_fae_acorn_lantern.glb` (failed floating-part check) was sitting next to an `11:40` `hf_fae_acorn_lantern.png` from an earlier run where `globe` was buried inside `cap`.
   - **Fix landed:** `run_compile_check` now unlinks any pre-existing `.glb`/`.png` up front and unlinks `out_glb` whenever `ok=False`, enforced by `test_anti_levitation_gate_catches_2mm_air_gap`. Stale `hf_fae_acorn_lantern.glb`, `hf_fae_acorn_lantern.png`, and `check_snail.glb` were deleted so `out_sand3d_hf/` contains zero fake-green outputs.
6. **Honest status of `hf_fae_acorn_lantern` at wrap-up (`not green yet`):**
   - We did **not** re-run `generate` after landing the AABB coordinate diagnostic + multi-fence fix because you asked to wrap up ASAP to save usage tokens. `out_sand3d_hf/hf_fae_acorn_lantern.py` and `out_sand3d_hf/receipts/hf_fae_acorn_lantern.json` remain as exact ground-truth receipts (`"ok": false`, Khronos `VALID`, failed `0.5mm` connected-solid gate).

### B. Adversarial Audit of the 4B Local Model & Remaining Gate Blind Spots

Inspecting `out_sand3d_hf/hf_fae_acorn_lantern.py` (`task-325` attempt 4) exposes three concrete failure modes in 4B `sand3d` generation:

1. **Swallowing / hiding parts at identical origins (`task-314`):**
   - On `task-314`, the 4B model satisfied "5 nodes, connected, Khronos VALID" by placing `globe` (`d=20`) completely inside `cap` (`d=120`). *Mitigated:* `run_compile_check` now rejects any mesh whose AABB lies 100% inside another mesh's AABB (`buried inside`).
2. **Coordinate blindness on retry (`task-325` attempt 4):**
   - When told only `disconnected floating mesh(es): ['arm_box', 'cap', 'sphere']`, the 4B model guessed `ARM_START_Y = 900` while `post` was at `y = -55..+55`, and extruded `arm_box` sideways via `ry=90`. *Mitigated:* Floating-mesh errors now print exact world mm bounds `(x=a..b, y=c..d, z=e..f)` for both the connected root structure and every floating mesh.
3. **Remaining unguarded blind spots (for next session):**
   - **AABB overlap != true triangle contact:** Two diagonal or L-shaped parts can have overlapping world AABBs while their actual triangles still have an air gap. Upgrading the connected-solid check from world-AABB overlap to `mathutils.bvhtree.BVHTree.FromObject` distance (`<= 0.5 mm`) will make air-gap cheating mathematically impossible.
   - **Inverted vertical semantics ("beneath" vs "above"):** In `hf_fae_acorn_lantern.py` lines 37–41, the 4B model placed `sphere` at `z = POST_TOP_Z + 60` *above* `cap` (`z = POST_TOP_Z + 40`) even though the prompt said *"hanging visibly beneath the cap"*. Pure geometry gates cannot tell "beneath" from "above" unless either directional constraints or a local VLM render check inspect the `.png`.

---

## 3. Exact Resume Commands

```bash
# 1. Verify environment, Metal GPU, corpus, and LoRA adapter
.venv-mini3d/bin/python tools/kolmogorov_mini3d.py doctor

# 2. Run all 6 physical honesty + parser unit tests
.venv-mini3d/bin/python -m unittest -v tools/test_kolmogorov_mini3d.py

# 3. Generate a Khronos-VALID + physically connected prop with the fine-tuned 4B LoRA
.venv-mini3d/bin/python tools/kolmogorov_mini3d.py generate \
  --id hf_fae_acorn_lantern \
  --prompt "Fae glade acorn street lantern: square dark walnut plinth (240x240x60 at z=0), 8-facet walnut post (d=110, h=1100 at z=60), horizontal brass arm box (60x260x50 centered at x=0, y=100, z=1160), brass acorn cap cone (d=180, h=70 at y=200, z=1090), and glowing amber acorn sphere (d=140 at y=200, z=970) touching beneath the cap"

# 4. Alternative preset: compare against untouched Qwen3.5-4B-GLB-3D-Coder (Sirpi MLX 4-bit)
.venv-mini3d/bin/python tools/kolmogorov_mini3d.py generate \
  --model glb-coder-4b --no-adapter \
  --id hf_test_bollard \
  --prompt "Chunky iron harbor bollard seated at z=0: base plate 260x260x40, column d=140 h=420 at z=40, mushroom cap d=200 h=60 at z=460"
```

---

## 4. Note for `../threejs-khr-garage` (`vehicleBuilder.ts`)

`CubicWave/sand3d/programs/_vehicle_shell.py` produces clean, zero-air-gap cars via 3-view CSG boolean intersection (`intersect(YZ_side, XY_plan, XZ_cross) - wheel_arches`, hollowed and sliced with `0.000 mm` shutlines), whereas `threejs-khr-garage/src/engine/vehicleBuilder.ts` lacked a CSG kernel and cheated overlap tests with `GAP = 0.004` floating 2D slabs. Adding `manifold-3d` (WASM) to `threejs-khr-garage` lets TypeScript execute the exact same 3-view boolean intersection + panel slicing directly in browser/Node with zero floating wafers.
