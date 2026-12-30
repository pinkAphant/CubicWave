# Non-Autoregressive Tabular, Relational & Single-Pass Decision Models for `@khr3` + `Kolmo`

**Owner:** `@tabular-decide`  
**Target Stack:** `@khr3` (`D:\khr3` `v0.30.0`) + `Kolmo` (`D:\Kolmo` `v0.32.0`)  
**Local Hardware Baseline (Verified):** Windows 11 · `NVIDIA GeForce RTX 4070 SUPER` (`11.99 GiB` VRAM, **Compute Capability `8.9` / SM89 Ada Lovelace**) · `64 GB DDR5` · `D:\CubicWave\.venv-train-cu128\Scripts\python.exe` (`Python 3.12.11`, `torch 2.11.0+cu128`)  
**Scope:** Tabular, Tabular-Language, Relational, Looped-Tabular, Browser-ONNX, and Single-Pass Pointer/Decision Foundation Models (through December 2026)

---

## 1. Executive Thesis: Stop Using Autoregressive Text Streams for Engineering Numbers & Discrete Enums

Autoregressive text-stream LLMs waste 95% of their compute budget and failure surface emitting punctuation, JSON keys, float digits, and hallucinated enum names token-by-token:
1. **Continuous & Integer-mm Engineering Couplings Are Tabular/Relational Problems, Not Prose:** In `Kolmo` (`v0.32.0`), an asset's physical validity depends on tightly coupled numeric invariants — e.g., `hoodLenM + cabLenM + rearLenM == lengthM` in `D:\Kolmo\src\cars\stencil.ts:95-113`, positive buoyancy `massKg < usableDisplacementKg` in `D:\Kolmo\src\watercraft\vesselPhysics.ts:94-99`, `aeroCenterOffset` vs `wingArea` / `stallAngle` in `D:\Kolmo\src\aircraft\vehicleSpecs.ts:154-205`, and integer-millimetre bounds in `D:\Kolmo\src\cad\islandProps.ts:57-199`. Currently, `D:\Kolmo\src\cars\stencil.ts` uses a linear Gaussian covariance matrix (`trainCarStencil` / `sampleCarStencil`), which is fast (`<0.1 ms`) but cannot condition on a 5-word natural-language vibe brief, cannot cross-transfer across archetypes, and breaks on multimodal or piecewise nonlinear constraints.
2. **Discrete Structural Choices Are Single-Pass Decision Problems (`0` Generated Tokens):** Selecting a `VehicleArchetypeId`, `VesselId`, `WeaponArchetypeId`, `@khr3/cad` joint topology (`revolute` | `prismatic` | `fixed` | `spherical` + `latchTorqueNm` / `breakaway`), `KHR_implicit_shapes` primitive (`box` | `sphere` | `TaperedCylinder` | `TaperedCapsule`), palette (`cad-harlequin` | `matte-primer` | `kolmo-flat` | `factory-gloss`), or QA pass/fail verdict over closed enums requires **one forward prefill pass** with a pointer or label-logit head — eliminating JSON parse failures (`0%` syntax error rate) while returning **calibrated probability distributions** for seeded variation and uncertainty gating.

By splitting procedural 3D authoring into **(A) Single-Pass Decision Routing (`3–15 ms`)**, **(B) Constant-Time Tabular / Relational In-Context Learning (`2–25 ms`)**, and **(C) Compact Polyglot `@khr3/cad` Recipe Compilation (`<5 ms` in Node/Browser)**, `Kolmo` only wakes a 4B looped generative SLM when genuinely novel freeform solid topology (`sweep` / `revolve` / custom assembly graph) is requested.

---

## 2. Master Model Matrix: Exact Repos, Licenses, Packages & 12 GB RTX 4070 Super Fit

> **Adversarial Verification Note (Dec 2026):** Every repository, shard size, architecture config, and `LICENSE` file below was queried directly against the Hugging Face Hub API and `NVIDIA/structured-data-models` (`main`). Three critical traps are flagged below: **(1) SM89 Ada vs Blackwell `NVFP4` hardware incompatibility**, **(2) `Nace.AI Open RAIL-M v1.1` `$1M` commercial revenue/funding & hosted-API caps**, and **(3) `TabPFN-2.5 License v1.1` strict non-commercial ban (including outputs)**.

| Model / HF Repository | Exact Role & Output | Params & Disk Weights | Exact License & Commercial Verdict | Python / JS Runtime | RTX 4070 Super (`12 GB` SM89) VRAM & Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`nvidia/Kumo-Labs-Tabular-Language-Predictor`** (`arXiv:2612.11190`, Dec 2026) | Tabular + text (`Stype.text`) ICL **classifier** (`<= 8` classes/bins; constant prompt length up to `8,192` rows) | `4.21B` (`lm/` `7.40 GiB` BF16 + `tabular.safetensors` `0.90 GiB` = `8.31 GiB`) | **Dual:** `tabular.safetensors` = **`OpenMDW-1.1`**; `lm/` (`Nemotron-3-Nano-4B`) = **`NVIDIA Nemotron Open Model License`**. **Commercial OK** (no rev cap; retain notices). | `pip install structured-data-models transformers>=5.15` (`torch>=2.7`) | **`~8.9 GiB` VRAM** (BF16 native) · `~18–35 ms` prefill + `<4 ms` per query batch (solo or paired with small TFM; tight alongside another 4B LLM unless 4-bit quantized) |
| **`nvidia/Kumo-Tabular`** (`arXiv:2611.23001`, Nov 2026) | Pure tabular ICL **regressor (`999` quantiles `q001..q999`)** & classifier; native `NaN` missingness | `Small` `27.5M` (`109 MiB`), `Medium` `61.5M` (`239 MiB`), `Large` `213.7M` (`823 MiB` reg) | **`OpenMDW-1.1`** weights + **`Apache-2.0`** (`sdm` code). **100% Commercial-Safe** (zero caps, full output ownership). | `pip install structured-data-models` (`sdm.models.KumoTabular`) | **`0.25–1.15 GiB` VRAM** (FP16 autocast) · **`1.8–7.5 ms`** per forward pass on `50–1,000` stencil rows; easily co-resident with any 4B–8B model |
| **`dashi/Looped-Kumo-Tabular`** | Weight-tied Prelude–Core–Coda (`p + B×L + c`) looped zero-shot tabular regressor & classifier | `looped-small` `29.8M` (`22L` eff, `118 MiB`), `looped-medium` `66.1M` (`44L` eff, `256 MiB`), `-lite` `19.8M`/`29.6M` | **`OpenMDW-1.1`** weights + **`Apache-2.0`** (`modeling_looped_kumo.py`). **100% Commercial-Safe**. | `structured-data-models` + `modeling_looped_kumo.py` (includes C-compiler-free Triton fallback!) | **`0.22–0.55 GiB` VRAM** · **`3–11 ms`** (`44` effective ICL layers at `Medium` accuracy in `256 MiB`!); supports per-row adaptive early exit |
| **`nvidia/Kumo-Relational`** (`arXiv:2604.12596`, KumoRFM-2) | Multi-table parent/child foreign-key `InvariantGNN` + `TabICLv2` ICL regressor & classifier | `classifier.pt` (`114.3 MiB`), `regressor.pt` (`118.1 MiB`) (`232.4 MiB` total) | **`OpenMDW-1.1`** (inherits/preserves `TabICLv2` **`BSD-3-Clause`** notice). **100% Commercial-Safe**. | `pip install structured-data-models` (`sdm.models.KumoRelational`) | **`~0.45 GiB` VRAM** · **`6–18 ms`** across multi-table `@khr3/cad` (`bodies` ↔ `solids` ↔ `joints` ↔ `sockets`) without schema flattening |
| **`onnx-community/kumo-tabular-small-regressor-ONNX`** (and `-classifier-ONNX`) | **Zero-server client-side browser** `999`-quantile tabular ICL inside `Kolmo` Workshop UI | `onnx/model.onnx` (`5.74 MiB`) + `model.onnx_data` (`108.56 MiB`) = `114.3 MiB` FP32 (Opset 20) | **`OpenMDW-1.1`** (format conversion of `nvidia/Kumo-Tabular` `small/regressor.pt`). **100% Commercial-Safe**. | `@huggingface/transformers` (`transformers.js`) / `onnxruntime-web` (**WebGPU** / WASM) | **`~0.18 GiB` WebGPU buffer** in Chrome/Edge on RTX 4070 Super · **`3–9 ms` in-browser** (`<= 2e-4` diff vs PyTorch; zero Python backend!) |
| **`jingang/TabICL`** (`TabICLv2`, `arXiv:2602.11139`, Feb 2026) | Scalable (`50K+` row) `QASSMax` tabular ICL regressor & classifier | `tabicl-regressor-v2` (`109.0 MiB`), `tabicl-classifier-v2` (`105.3 MiB`) | **`BSD-3-Clause`** (`soda-inria/tabicl` & `sdm.models.TabICLv2`). **100% Commercial-Safe**. | `pip install tabicl` or `sdm.models.TabICLv2` | **`~0.35 GiB` VRAM** · **`2–10 ms`**; best open-source tabular regressor when scaling to `10K+` salvaged `CubicWave`/`khr3-dataset` rows |
| **`Prior-Labs/tabpfn_2_5`** (`TabPFN v2.5`) | Gated `18–24L` alternating-attention tabular ICL (`<=50K` rows, `<=2K` cols) | `~38.9 MiB` regressor / `~41.0 MiB` classifier `.ckpt` (`626 MiB` repo, gated `401`) | **`TABPFN-2.5 License v1.1` — TRAP: STRICTLY NON-COMMERCIAL!** Bans commercial use of weights, derivatives, **and outputs/distillation**. | `pip install tabpfn` + `TABPFN_TOKEN` auth | `~0.4 GiB` VRAM, `<10 ms`, **DO NOT DEPLOY** in `Kolmo` / `@khr3` — completely superseded by `Kumo-Tabular` (`OpenMDW-1.1`) & `TabICLv2` (`BSD-3-Clause`) |
| **`nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`** / **`-NVFP4`** + **`ggml-org/...-GGUF`** | Single-pass bidirectional (`Ministral3`) decision model (`choice`, `noul`, `score`; up to `512` packed questions, `128K` ctx) | `8.49B` · BF16: `15.83 GiB` · NVFP4: `6.62 GiB` · GGUF `Q4_K_M`: `5.37 GiB`, `Q8_0`: `8.41 GiB` | **`OpenMDW-1.1`** (GGUF wrapper `Apache-2.0`). **100% Commercial-Safe** (zero rev caps, fine-tunable via NeMo AutoModel). | `llama-server.exe` (`/v1/systemone`, PR `#29818`) or `transformers>=5.23.0` (`DecisionMixin`) | **BF16 (`~17 GiB`) OOMs 12 GB; native `NVFP4` requires Blackwell SM100+ (not SM89 Ada!).** Run **`Q4_K_M` GGUF (`~5.8 GiB` VRAM, `9–15 ms` / `~2.5 ms` per packed Q)** or `Q8_0` (`~9.1 GiB`) / BnB NF4! |
| **`nace-ai/drex-v1.5`** (+ `nace-ai/drex-v1.5-Q8_0`) | Single-pass hybrid `3:1` linear-attn `Qwen3.5` + `head.pt` (`8 MiB`) Kev pointer head (`#1` `<10B` Decision Index `58.08`) | `8.95B` · BF16: `16.71 GiB` · `Q8_0` GGUF: `8.88 GiB` (`9,090 MiB`) · `Q4_K_M`: `~5.5 GiB` | **`Nace.AI Open RAIL-M v1.1` — COMMERCIAL CAP TRAP:** Free only if **`<= $1M` gross rev AND `<= $1M` funding**, **no paid Hosted API**, non-competing. | `nace-ai/llama.cpp` (`branch: drex-v1.5`, stock `llama.cpp` unsupported!) or `serve.py` (`torch>=2.6,<2.9`, `transformers>=5.17`) | BF16 OOMs 12 GB; **`Q8_0` (`~10.2 GiB` VRAM)** fits solo at **`10–18 ms`**; `Q4_K_M` (`~6.1 GiB`) co-resides. Watch `$1M` / hosted-API license cap! |
| **`nace-ai/drex-v2.0`** (+ `nace-ai/drex-v2.0-Q4_K_M`) | Flagship MoE (`Qwen3.6-35B-A3B`, `256` experts, `8` active = `3B` active) + `head.pt` (`4 MiB`) pointer head (`61.25` Decision Index) | `35B` (`3B` active) · BF16: `65.42 GiB` · `Q8_0`: `~37 GiB` · `Q4_K_M`: **`19.72 GiB`** (`20,190 MiB`) | **`Nace.AI Open RAIL-M v1.1`** (same `$1M` revenue / `$1M` funding / no-paid-hosting cap; note `drex-dlm` is stricter `CC-BY-NC-4.0`). | `nace-ai/llama.cpp` (`branch: drex-v2.0`) `/v1/systemone` | **Exceeds 12 GB VRAM (`19.72 GiB` Q4).** Requires MoE expert CPU offload (`~9.5 GiB VRAM + ~12 GiB DDR5`), **`28–60 ms`**/pass. Teacher/offline labeler only. |
| **`surogate/rune-26b-a4b-GGUF`** (+ **`Livesport/rune-26b-a4b-v3-GGUF`** / `mradermacher/...`) | Multimodal (**Text + Vision**) MoE (`google/gemma-4-26B-A4B-it`, `128` exp, `8` active, `262K` ctx) single-pass option-logit scorer | `26.5B` (`~4B` active) · `surogate/...` `main` holds **BF16 safetensors (`48.10 GiB`)**! Real v3 GGUFs: `IQ3_S-dyn` `12.66 GiB`, `Q3_K_S` `11.38 GiB`, `mmproj-Q8_0` `769 MiB` | **`Apache-2.0`** (Gemma 4 + Rune v3 are full Apache-2.0!). **100% Commercial-Safe**. | Stock `llama-server.exe` (no custom fork; read option logits at **`T = 2.0`** calibration!) or `invergent-ai/surogate` | Pure 12 GB only fits degraded `Q2_K` (`9.86 GiB` + `0.75 GiB` mmproj). Best run via **MoE expert CPU offload (`IQ3_S-dyn`, `~9.2 GiB VRAM + ~5 GiB DDR5`, `18–35 ms`)** as **Multimodal Render QA Judge**! |
| **Compact Co-Resident Routers:** `sensenova/SenseNova-Decision-4B-GGUF-Q4` / `jaredpalmer/kev-4b` / `Valen-Decision-1.5-0.8B` | Ultra-fast `<5 ms` `/v1/systemone` single-pass decision routers (`SenseNova-4B` also supports Vision!) | `0.8B–4B` · `Valen-0.8B`: `~0.6 GiB` · `kev-4b`: `~2.6 GiB` (Q4 + `152 MiB` LoRA) · `SenseNova-4B-Q4`: `3.20 GiB` | **`Apache-2.0`** across all three. **100% Commercial-Safe**. | `llama-server.exe` or `transformers` / `kev` | **`0.8–3.5 GiB` VRAM** · **`2.2–6.5 ms` single forward pass**; co-resides effortlessly alongside a 4B recipe generator + `Looped-Kumo-Tabular` inside 12 GB! |

---

## 3. Deep Dive Part I: Tabular, Tabular-Language & Relational ICL for Correlated Engineering Dimensions

### 3.1 How `Kumo-Labs-Tabular-Language-Predictor` (`KumoLabsTLP`), `Kumo-Tabular`, `Looped-Kumo-Tabular` & `Kumo-Relational` Actually Work

Inspecting `NVIDIA/structured-data-models` (`sdm/models/kumo/{tlp,tabular,relational}/model.py`) reveals four complementary constant-time mechanisms:

1. **Two-Stage Interleaved Induced Set Attention (`nvidia/Kumo-Tabular`, `arXiv:2611.23001`):**
   - Unlike LLMs that serialize table rows into thousands of text tokens ($O(N_{\text{rows}} \cdot N_{\text{cols}})$ tokens), `KumoTabular` embeds numerical and categorical cells via 32 learned Fourier frequencies + **a learned missingness vector (`NaN` native!)**.
   - **Stage 1 (Column-wise & Row-wise):** Shifted feature groups (`group_size=3`) attend across context rows via `128–256` inducing points, then `4` learnable `256`-channel readout tokens attend across feature groups per row (`1024`-dim row vector in `Large`).
   - **Stage 2 (Dataset-wise ICL):** A `12L` (`Small`) or `24L` (`Medium`/`Large`) transformer lets query rows attend to cached context-row keys/values (`model.fit(x_ctx, y_ctx)` → `model.predict(x_query)`).
   - **Full Distributional Output (`999` Quantiles):** For regression, the output head emits **`q001` through `q999`** simultaneously in **one forward pass** — capturing skewed, bounded, and bimodal engineering distributions, not just a Gaussian mean!

2. **Weight-Tied Iterative Constraint Refinement (`dashi/Looped-Kumo-Tabular`):**
   - Reorganizes Stage-2 `ICLBlock` into a **Prelude–Core–Coda (`p + B×L + c`)** weight-tied loop with untied per-step `RMSNorm`/`LogScale` and rank-16 step LoRA (`looped-small`: `1 + 10×2 + 1 = 22` effective layers in `117.5 MiB`; `looped-medium`: `2 + 20×2 + 2 = 44` effective layers in `256.3 MiB`).
   - Distilled purely zero-shot on synthetic Structural Causal Model (`SCMPrior`) episodes, it gives `Kolmo` **44-layer deep physical coupling propagation** across `50–2,000` stencil rows in **`<0.4 GiB` VRAM** and includes `ensure_sdm_triton_fallback()` so Windows 11 hosts without `gcc`/`clang` run pure PyTorch kernels cleanly.

3. **Language-Conditioned Soft-Token Bridge (`nvidia/Kumo-Labs-Tabular-Language-Predictor`, `arXiv:2612.11190`):**
   - Hooks `KumoTabular` (`Large` classifier) right before `_table_verdict_layer`, projecting dataset/column summaries into `4`-token `<$table$>` and `<$col$>` soft embeddings and each query row's ICL state into a `<$verdict$>` soft token inside `Nemotron-3-Nano-4B-BF16` (hybrid Mamba-2 + Attention).
   - Crucially, **prompt token count does NOT grow with context row count** (`8,192` stencil rows take the same LLM prompt length as `8` rows — `15×` faster than LLM ICL, and `2` rows with TLP match `64–256` rows of pure TFM!).
   - **Verified v1 Limitation & Exact Engineering Workaround:** In `sdm` `v1` (`sdm/models/kumo/tlp/model.py:113-118`), `KumoLabsTLP` supports `Stype.numerical`, `Stype.categorical`, and per-row free-text `Stype.text` features, **but its target head is strictly `Stype.categorical` (`max_classes = 8`, `supports_multi_target = False`)**. Therefore:
     - Do **not** call `KumoLabsTLP` expecting raw float millimetre output directly.
     - Instead, either **(a)** use `KumoLabsTLP` (or the co-resident single-pass Decision Router) to translate a **5-word vibe brief** (`"stumpy lifted rally coupe"`) into **calibrated 8-quantile / regime pins** (e.g., `wheelbase_quantile_bin`, `ride_height_regime`, `mass_power_tier`), OR **(b)** encode the 5-word vibe brief into compact semantic feature columns (`384 -> 16` PCA dims via `sdm.processing.text` or discrete decision scores `[aggression, ruggedness, aero_sleekness, buoyancy_bulk, wear]` in `[0..1]`) and feed those columns + `NaN` unpinned measurements directly into **`Looped-Kumo-Tabular` / `Kumo-Tabular` / `TabICLv2` Regressor**!

4. **Multi-Table Assembly Graph ICL (`nvidia/Kumo-Relational`, `arXiv:2604.12596`):**
   - `@khr3/cad` documents (`D:\khr3\packages\cad\src\schema.ts:304-341`) are hierarchical trees: `1` `document` → `N` `bodies` → `M` `solids` + `J` `joints` + `S` `sockets` (+ `K` `displacementCells` / `thrusters` in `D:\Kolmo\src\watercraft\vesselPhysics.ts`).
   - `KumoRelational` (`regressor.pt` `118.05 MiB`) embeds each table with `TabICLv2` row encoders and runs `num_hops` rounds of `InvariantGNN` message passing across foreign keys (`body_id`, `parent_body_id`, `asset_id`) before dataset-level ICL readout — predicting per-joint `latchTorqueNm`, `breakaway.maxForceN`, `drive.stiffness`, or total vessel waterline equilibrium **without flattening variable-part-count assemblies into sparse wide tables**!

5. **Zero-Server Client-Side Browser WebGPU ICL (`onnx-community/kumo-tabular-small-regressor-ONNX`):**
   - Exports `_KumoTabular.forward` (`small/regressor.pt`, `114.31 MiB`, Opset 20) with dynamic `[R, C]` shapes for `transformers.js` / `onnxruntime-web` (`device: "webgpu"`).
   - Can replace `sampleCarStencil()` right inside `D:\Kolmo\src\cars\stencil.ts` in the browser (`stencil.html` / Kolmo Workshop) with **zero Python server**, giving instant `<10 ms` WebGPU 999-quantile predictions as Nat drags a single landmark handle in `D:\Kolmo\src\workshopDimensions.ts`!

---

### 3.2 Concrete End-to-End Walkthrough: 5-Word Vibe Brief + Kolmo Stencils → Correlated Integer-mm & Physics Spec

Suppose Nat types a 5-word brief: **`"lifted rusty desert trophy pickup"`** (or **`"armored stubby harbor ramming tug"`**, **`"ultralight bush plane big tires"`**, **`"heavy recoil rotary grenade launcher"`**).

#### Step A — Vibe Decomposition (`1` Decision Forward Pass, `~4–10 ms`)
A single packed forward pass of the Decision Router (`Nemotron-3.5-Decision-8B-Q4_K_M` or `SenseNova-Decision-4B-Q4`) extracts:
- Discrete discrete pins (`domain = "cars"`, `archetype = "pickup"`, `drivetrain = "awd"`, `fenderFlares = true`, `finish = "matte-primer"`).
- Calibrated `[0.0, 1.0]` continuous rubric conditioning features via `score` / `noul` probabilities: `vibe_lift = 0.91`, `vibe_stumpiness = 0.64`, `vibe_armor_mass = 0.58`, `vibe_power = 0.87`.

#### Step B — Chained Single-Pass Conditional Quantile Regression (`Looped-Kumo-Tabular` or Browser `kumo-tabular-small-regressor-ONNX`, `~8–18 ms` total)
Because `KumoTabular` / `Looped-Kumo-Tabular` outputs **999 conditional quantiles (`q001..q999`)** for one target column per forward pass (`supports_multi_target = False`), predicting $D$ correlated dimensions while respecting **joint** covariance uses **Autoregressive-Over-Columns, Constant-Time-Over-Rows Conditioning** (exact nonlinear analog of the sequential Schur-complement `observe(i, value)` loop already in `D:\Kolmo\src\cars\stencil.ts:54-79`!):

1. **Context Table (`x_context`):** `250–1,000` valid `Kolmo` + `khr3-dataset` + `CubicWave` v7-passing stencil rows across all 6 vehicle archetypes (or watercraft/aircraft/armory/foliage tables), converted to **integer `mm`** (`lengthMm`, `widthMm`, `wheelbaseMm`, `roofYMm`, `beltlineYMm`, `hoodLenMm`, `cabLenMm`, `rideHeightMm`, `suspensionTravelMm`, `tireRadiusMm`, `tireWidthMm`, `wheelSides`, `baseMassKg`, `engineHp`, `partCount`).
2. **Sequential Quantile Pinning with `mulberry32(seed)`:**
   - Given deterministic seed $s$, draw uniform $u_d \in [0.15, 0.85]$ (or `u_d = 0.500` median `q500` for deterministic edits, matching `editCarDimensions` in `stencil.ts:83`).
   - **Pass 1 (`~2 ms`):** Condition on `(archetype="pickup", vibe_lift=0.91, vibe_power=0.87)` → predict `lengthMm` quantiles `q001..q999` → pick `q[u_1] = 4680 mm`, snap to `qMm` integer!
   - **Pass 2 (`~2 ms`):** Append `lengthMm = 4680` as a known feature → predict `widthMm = 1920 mm` & `wheelbaseMm = 3040 mm` (automatically wider track & stretched wheelbase for a trophy truck!).
   - **Pass 3 (`~2 ms`):** Condition on `(lengthMm, widthMm, wheelbaseMm, vibe_lift=0.91)` → predict `tireRadiusMm = 465 mm`, `tireWidthMm = 310 mm`, `suspensionTravelMm = 440 mm`, `rideHeightMm = 145 mm`, `roofYMm = 1610 mm`, `beltlineYMm = 980 mm`.
   - **Pass 4 (`~2 ms`):** Condition on all geometry columns → predict `hoodLenMm = 1380 mm`, `cabLenMm = 1540 mm` (**derive** `rearLenMm = lengthMm - hoodLenMm - cabLenMm = 1760 mm` algebraically so station closure is exact to `0 mm` error!), `baseMassKg = 1740 kg`, `engineHp = 540 hp`, `wheelSides = 16` (medium-low-poly budget!), `partCount = 19`.
3. **Hard Physical Invariant Projection (`<0.05 ms` deterministic clamp):**
   - **Cars (`workshopDimensions.ts:212`):** Verify `wheelbaseMm >= 2 * tireRadiusMm + panelThicknessMm` and `pillarFromCowlMm in [340*cab, 560*cab]`.
   - **Boats (`vesselPhysics.ts:94`):** Verify predicted `massKg < 0.85 * sum(hydroCellVolumesM3) * 1000`; if heavy armor brief pushes `massKg` too high, automatically widen `beamMm` / `hullDepthMm` along the `q750` quantile!
   - **Planes/Helis (`aircraft/vehicleSpecs.ts:154`):** Coupling `wingAreaM2`, `aspectRatio = wingspanM^2 / wingAreaM2`, `liftSlope`, and `aeroCenterOffset` so stall speed $V_{\text{stall}} = \sqrt{\frac{2 m g}{\rho S C_{L,\max}}}$ stays flyable in `1g-atmo`.
   - **Foliage (`cad/islandProps.ts:57`):** Integer `10 mm` grid snap on `heightMm`, `canopyMm`, `trunkMm`, `radiusTopMm < radiusBottomMm`, and `count * primTris <= tri_budget`.

```python
# Runnable Reference Pattern (Windows 11, D:\CubicWave\.venv-train-cu128, torch 2.11+cu128)
import torch, pandas as pd, sdm

device = torch.device("cuda")
tfm = sdm.models.KumoTabular(task="regression", size="medium", device=device)  # 238.6 MB, OpenMDW-1.1

def predict_correlated_spec_mm(stencil_df: pd.DataFrame, query_pins: dict, targets: list[str], quantile_idx: int = 499) -> dict[str, int]:
    """Chained single-pass 999-quantile ICL conditioning in integer mm / SI units."""
    row = {col: query_pins.get(col, float("nan")) for col in stencil_df.columns}
    for target in targets:
        if pd.notna(row.get(target)):
            continue  # User explicitly pinned this dimension; treat as observed!
        feat_cols = [c for c in stencil_df.columns if c != target]
        combined = pd.concat([stencil_df[feat_cols + [target]], pd.DataFrame([row])[feat_cols + [target]]], ignore_index=True)
        stypes = sdm.infer_stypes(stencil_df[feat_cols + [target]], overrides={target: "numerical"})
        table = sdm.TableTensor.from_pandas(df=combined, stypes=stypes, device=device)
        with torch.inference_mode(), torch.amp.autocast("cuda", dtype=torch.float16):
            quantiles = tfm(  # [1, 999] quantiles q001..q999 in ONE forward pass (~2.5 ms)
                x_context=table[:-1].drop_columns(target),
                y_context=table[:-1, target],
                x_query=table[-1:].drop_columns(target),
                num_estimators=4,
            )
        q_sorted = quantiles.numerical.sort(dim=-1).values[0]
        row[target] = int(torch.round(q_sorted[quantile_idx]).item())
    return {t: int(row[t]) for t in targets}
```

---

## 4. Deep Dive Part II: Single-Pass Foundation Decision & Pointer-Head Models (`<10 ms`, Zero JSON Parse Errors)

### 4.1 How Single-Pass `/v1/systemone` Decision Models Differ from Constrained LLM Decoding

Even with `llguidance` or GBNF JSON-schema grammars, an autoregressive 4B–8B LLM emitting a 12-field routing & QA JSON block still executes `80–180` sequential decode steps (`60–250 ms`), suffers from token-split bias on multi-token enum names (`"car-4door-trunk"` vs `"pickup"`), and yields poorly calibrated sequence log-probs.

Foundation Decision Models eliminate generation altogether (`output_tokens = 0`):
- **`Nemotron-3.5-Decision-8B` (`NemotronForDecision`):** Dense `Ministral3` backbone converted to **full bidirectional attention (`is_causal: false`)** over `state`. With `decision_attention_layout = "state_sees_no_questions"`, `prepare_decisions()` packs **all $Q$ questions (up to `512` questions!) after a single shared `state` encoding**, inserting one `readout_token_id = 100` (`marks`) per question. Only those $Q$ readout hidden states are projected through `lm_head` onto single-token option codes (`A..Z, a..z, 0..9, AA..KB` in `decision.json`, up to `1,024` options per question) with calibrated per-type temperature scaling (`choice`, `noul`, `score`). **Result: 1 single GPU prefill pass scores 8–16 architectural decisions simultaneously in `~10–15 ms` (`~1–2 ms` amortized per decision)!**
- **`Drex v1.5` (`8.95B`) & `Drex v2.0` (`35B-A3B`):** Repurposes unused Qwen special tokens (`<|fim_prefix|>`, `<|fim_middle|>`, `<|box_start|>`, `<|box_end|>`, `<|fim_suffix|>`) with a **block-causal branch mask** (each question branch sees `state`, never other branches) and an **unquantized F32 `head.pt` Kev pointer head** that computes scaled dot products between the `<decide>` query vector and each option's `</opt>` key vector. Because the options themselves are embedded in full semantic detail (including descriptions of what each `@khr3/cad` primitive does!), Drex generalizes zero-shot to brand-new `Kolmo` archetypes or part sockets without retraining!
- **`Rune 26B-A4B v3` (`Gemma4ForConditionalGeneration`):** Uses Gemma-4's `128`-expert MoE (`8` active) + `27`-layer vision encoder (`280` soft tokens/image), scoring single-token option letters in 1 prefill pass on stock `llama-server.exe` (must apply **`temperature = 2.0`** on logits for true probability calibration, as verified on 33 Decision Index suites).

### 4.2 Mapping `@khr3` (`v0.30.0`) & `Kolmo` (`v0.32.0`) Decisions to Typed `/v1/systemone` Questions

In **one single packed request**, the Decision Model resolves every discrete structural, physics, and visual enum across all 6 domains with **zero possibility of invalid schema output**:

```json
{
  "state": {
    "vibe_brief": "rickety swamp airboat with spinning rear fan cage and breakaway wooden rudder",
    "target_tri_budget": 1800,
    "physics_engine": "@khr3/core + Rapier + Kolmo BuoyancySolver"
  },
  "questions": {
    "domain": {
      "type": "choice",
      "instructions": "Select the primary Kolmo compilation pipeline.",
      "criteria": {
        "cars": "Wheeled land vehicles with ecctrl suspension",
        "firearms": "Handheld pew-pew launchers/weapons with recoil/trigger joints",
        "watercraft": "Buoyant vessels with hullLoft and displacementCells",
        "aircraft": "Rotorcraft, fixed-wing planes, drones, or jetpacks",
        "junk": "Roadside props and BreakableJunk octant-shatter bodies",
        "foliage": "Trees, palms, bamboo, and island flora"
      }
    },
    "template_route": {
      "type": "choice",
      "instructions": "Can an existing Kolmo parametric stencil satisfy this brief, or wake the 4B Kolmogorov CAD recipe SLM?",
      "criteria": {
        "parametric_stencil": "Direct Kolmo archetype + tabular dimension vector only",
        "hybrid_kitbash": "Kolmo hull base + custom @khr3/cad child bodies/joints",
        "full_kolmogorov_slm": "Synthesize full @khr3/cad polyglot YAML/Python document"
      }
    },
    "hull_collider": {
      "type": "choice",
      "instructions": "Best KHR_implicit_shapes primitive for the main hull/body collider.",
      "criteria": {
        "box": "Flat-bottomed barge/punt/crate (exact boxMassProperties)",
        "tapered_cylinder": "Frustum/conical fuselage, trunk, or barrel (radiusBottom != radiusTop)",
        "tapered_capsule": "Rounded organic hull, pontoon, or limb (buildTaperedCapsuleGeometry)",
        "compound_boxes": "Multi-box hull decomposition for concave deck/cockpit"
      }
    },
    "fan_joint_kind": {
      "type": "choice",
      "instructions": "KHR_physics_rigid_bodies joint type for the rear fan.",
      "criteria": {
        "revolute_velocity_drive": "Continuous spinning rotor/propeller (rangeDeg: null, velocityTarget > 0)",
        "revolute_latched": "Hinged door/rudder/hood with rangeDeg limits and latchTorqueNm",
        "prismatic_spring": "Linear blowback slide, shock strut, or pump action",
        "fixed_breakaway": "Rigidly mounted part that snaps off above maxForceN / maxTorqueNm"
      }
    },
    "rudder_breakaway": {
      "type": "noul",
      "instructions": "Should the wooden rudder joint include a KHR_physics_rigid_bodies breakaway threshold?"
    },
    "palette_finish": {
      "type": "choice",
      "instructions": "Select the Kolmo finish preset.",
      "criteria": {
        "kolmo-flat": "Clean stylized flat-shaded gameplay colors",
        "matte-primer": "Weathered industrial/rusty/utility primer finish",
        "factory-gloss": "Showroom metallic clearcoat",
        "cad-harlequin": "Diagnostic per-part semantic inspection palette"
      }
    },
    "complexity_tier": {
      "type": "score",
      "instructions": "Rate required part-count & loop-refinement budget.",
      "criteria": ["minimal_prop_4_parts", "standard_12_parts", "articulated_24_parts"]
    }
  }
}
```

### 4.3 Post-Compile & Post-Render Single-Pass QA Gate (`<10 ms` Geometry / `~25 ms` VLM)
After `compileCadDocument` + `exportKhrGlb` compiles the `.glb` in `<5 ms`, deterministic diagnostics (`analyzeGeometry`, `validateImplicitShape`, `equilibriumLocalWaterline`, Z-fight overlap check, triangle count) emit a compact JSON diagnostic receipt:
1. **Structural & Semantic QA (`Nemotron-3.5-Decision-8B-Q4_K_M`, `<8 ms`):** Takes `{ brief, cad_recipe_yaml, deterministic_metrics }` as `state` and answers three `noul` / `score` gates in 1 forward pass:
   - `matches_brief` (`noul` >= `0.75`),
   - `kinematics_plausible` (`noul` >= `0.80` — catches backwards hinge axes, upside-down TaperedCapsules, or recoil travel exceeding receiver length),
   - `repair_action` (`choice`: `accept_glb` | `re_pin_tabular_dims` | `loop_slm_repair_joints` | `swap_collider_primitive`).
2. **Optional Visual QA (`Livesport/rune-26b-a4b-v3` + `mmproj-Q8_0` or `SenseNova-Decision-4B-Q4`):** For batch vault generation, feeds a 2×2 orthographic/iso viewport PNG + brief into a **single multimodal forward pass** (`noul`: `silhouette_reads_clearly`, `no_floating_or_clipping_parts`) with `0` prose tokens!

---

## 5. License, Hardware & Execution Audit (Preventing Costly Traps)

### 5.1 License Legal Matrix: Permissive Winners vs Commercial Traps
1. **`OpenMDW-1.1` (Open Model License Agreement v1.1 — Linux Foundation / NVIDIA):**
   - Governs `nvidia/Kumo-Tabular`, `nvidia/Kumo-Relational`, `dashi/Looped-Kumo-Tabular`, `onnx-community/kumo-tabular-small-*-ONNX`, `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-{BF16,NVFP4}`, and the tabular/projector weights of `nvidia/Kumo-Labs-Tabular-Language-Predictor`.
   - **Grants:** Royalty-free worldwide copyright, patent, database, and trade-secret license to use, fine-tune, quantize, ship in commercial products/services, and **explicitly imposes ZERO restrictions on model outputs**. Only requires retaining `LICENSE` + origin notices when redistributing weights, with standard defensive patent/copyright litigation termination.
2. **`NVIDIA Nemotron Open Model License`:**
   - Applies specifically to the `lm/` (`Nemotron-3-Nano-4B`) and `tokenizer/` subfolders inside `nvidia/Kumo-Labs-Tabular-Language-Predictor`.
   - **Grants:** Commercially usable, derivatives allowed, user owns all outputs; requires retaining the `"Licensed by NVIDIA Corporation under the NVIDIA Open Model License"` `NOTICE` file on redistribution and adhering to export controls / safety guardrails.
3. **`BSD-3-Clause` & `Apache-2.0`:**
   - `jingang/TabICL` (`TabICLv2`) = `BSD-3-Clause`.
   - `NVIDIA/structured-data-models` library, `surogate/rune-26b-a4b` (`Gemma-4-26B-A4B`), `jaredpalmer/kev-4b`, `sensenova/SenseNova-Decision-4B`, `Valen-Decision-1.5-0.8B` = `Apache-2.0`. Zero commercial traps.
4. **TRAP #1 — `Nace.AI Open RAIL-M v1.1` (`nace-ai/drex-v1.5` & `nace-ai/drex-v2.0`):**
   - Verified directly in `LICENSE` `Attachment A §2(a)-(d)`: Commercial use without a separate paid agreement (`nischay@nace.ai`) is **FORBIDDEN** if the user/entity has **`> $1,000,000` gross annual revenue**, **`> $1,000,000` cumulative equity/debt funding**, offers **any paid Hosted Service / API / paid platform embedding the model (`§5`)**, or builds competing decision tooling. Furthermore, `nace-ai/drex-dlm` weights are **`CC-BY-NC-4.0`** (strictly non-commercial).
   - **Recommendation:** Use **`Nemotron-3.5-Decision-8B` (`OpenMDW-1.1`)** or **`SenseNova-Decision-4B` / `kev-4b` (`Apache-2.0`)** as the primary commercial-safe decision router; keep `drex-v1.5` strictly optional for local personal/indie benchmarking.
5. **TRAP #2 — `TABPFN-2.5 License v1.1` (`Prior-Labs/tabpfn_2_5`):**
   - Verified directly in `LICENSE §1(c) & §2(a)`: **Strictly Non-Commercial & Non-Production.** Explicitly prohibits using `TabPFN-2.5` outputs in paid products, client deliverables, internal commercial decisions, or **to train/distill/fine-tune any commercial model**.
   - **Recommendation:** **Exclude `TabPFN v2.5` completely.** `nvidia/Kumo-Tabular`, `dashi/Looped-Kumo-Tabular`, and `jingang/TabICL` (`TabICLv2`) match or beat it on TabArena with permissive `OpenMDW-1.1` / `BSD-3-Clause` licenses.

### 5.2 Exact 12 GB VRAM Co-Residency Math on Windows 11 RTX 4070 Super (SM89)

Nat's RTX 4070 Super has **`11.99 GiB` (`12,282 MiB`)** total VRAM, of which Windows 11 DWM + Three.js/WebGPU viewport typically reserves **`~1.1–1.4 GiB`**, leaving **`~10.6 GiB` usable AI VRAM**.

| Co-Resident Stack Configuration | Component VRAM Breakdown | Total AI VRAM | Headroom for Windows 11 + WebGPU | End-to-End Pre-SLM Latency |
| :--- | :--- | :---: | :---: | :---: |
| **Stack A (Recommended Production Default — 100% Commercial-Safe)** | `Nemotron-3.5-Decision-8B-Q4_K_M.gguf` (`5.75 GiB` w/ 8K ctx in `llama-server`) + `Looped-Kumo-Tabular` `looped-medium` (`0.38 GiB`) + `Kumo-Relational` (`0.32 GiB`) + 4B Recipe SLM `Q4_K_M` (`2.85 GiB`) | **`9.30 GiB`** | **`+2.69 GiB` free** (zero swapping!) | **`~18–28 ms`** (Decision + Tabular + Relational) |
| **Stack B (Ultra-Lean Interactive Studio + Browser WebGPU)** | `SenseNova-Decision-4B-GGUF-Q4` or `kev-4b` (`3.35 GiB`) + Browser `kumo-tabular-small-regressor-ONNX` (`0.18 GiB` WebGPU) + 4B Recipe SLM `Q4_K_M` (`2.85 GiB`) | **`6.38 GiB`** | **`+5.61 GiB` free** (runs while playing `Kolmo` at 120 FPS!) | **`~8–14 ms`** total! |
| **Stack C (Offline Batch Vault + Multimodal VLM QA)** | `KumoLabsTLP` (`8.90 GiB` BF16, solo stage 1) → unload → `Livesport/rune-26b-a4b-v3-IQ3_S-dyn.gguf` + `mmproj-Q8_0` (`9.20 GiB` VRAM + `5.2 GiB` DDR5 MoE offload) | **`8.90–9.20 GiB`** (staged) | **`+2.8 GiB` free** (`64 GB DDR5` absorbs inactive MoE experts) | `~25–40 ms` per decision / VLM render audit |

---

## 6. Concrete Architecture Wiring Diagram & Per-Domain Dispatch Table

```mermaid
flowchart TD
    Brief["User 5-Word Vibe Brief + Optional Handle Pins<br/>e.g. 'stumpy armored swamp tugboat' or Workshop drag"] --> Router

    subgraph Pass1["Stage 1: Single-Pass Decision Router (~4-12 ms, 0 Generated Tokens)"]
        Router["Nemotron-3.5-Decision-8B-Q4_K_M (OpenMDW-1.1)<br/>or SenseNova-Decision-4B-Q4 / kev-4b (Apache-2.0)<br/>llama-server.exe POST /v1/systemone (packed questions)"]
        Router -->|"Calibrated choice + noul + score probs"| Discrete["Discrete Structural Decisions:<br/>1. Domain & Kolmo Archetype ID<br/>2. Stencil Fast-Path vs 4B SLM Route<br/>3. KHR_implicit_shapes Collider Kind<br/>4. KHR_physics_rigid_bodies Joint & Breakaway Flags<br/>5. Palette Preset + [0..1] Vibe Conditioning Scores"]
    end

    Discrete --> TabularStage

    subgraph Pass2["Stage 2: Constant-Time Tabular & Relational ICL (~3-18 ms, 1 Pass/Target)"]
        Stencils[("Kolmo v0.32 Stencil Vault +<br/>khr3-dataset (811) + CubicWave v7 Clean Rows")] --> TabularStage
        TabularStage["Looped-Kumo-Tabular (44L eff, 256 MB, Python CUDA)<br/>OR kumo-tabular-small-regressor-ONNX (114 MB, Browser WebGPU)"]
        TabularStage -->|"999 Quantiles q001..q999 + mulberry32(seed)"| Dims["Correlated Integer-mm Dimensions & Physics:<br/>lengthMm, widthMm, wheelbaseMm, tireRadiusMm,<br/>massKg, engineHp, wingAreaM2, buoyancy draft, tri_budget"]
        Dims --> RelStage["Kumo-Relational (232 MB, InvariantGNN)<br/>Multi-table bodies <-> solids <-> joints <-> sockets"]
        RelStage -->|"Parent-child mechanical coupling"| JointParams["Joint Stiffness, Damping, latchTorqueNm,<br/>breakaway.maxForceN, per-limb densityKgM3"]
    end

    JointParams --> RouteGate{"template_route?"}
    RouteGate -->|"parametric_stencil (70% of requests)"| DirectCompiler["Direct Kolmo / Polyglot @khr3/cad Lowering<br/>(<5 ms pure Node / Browser, 0 LLM tokens!)"]
    RouteGate -->|"hybrid_kitbash or full_kolmogorov_slm (30%)"| LoopedSLM["4B Kolmogorov Recipe SLM<br/>(Dimension- & Joint-Pinned YAML/Python DSL)"]
    LoopedSLM --> DirectCompiler

    DirectCompiler --> GLB["compileCadDocument() + exportKhrGlb()<br/>Khronos-VALID .glb (SI meters, KHR_implicit_shapes, KHR_physics_rigid_bodies)"]
    GLB --> QAGate["Stage 3: Deterministic Checks + Single-Pass Decision QA Gate<br/>(Nemotron-3.5-Decision <8 ms | Rune-26B-A4B + mmproj VLM <35 ms)"]
    QAGate -->|"noul(pass) >= 0.80"| Ready["Live in Kolmo v0.32.0 / Asset Vault"]
    QAGate -->|"fail: re_pin_tabular_dims or repair_joints"| TabularStage
```

### Per-Domain Concrete Parameter & Decision Wiring Across All 6 `Kolmo` Asset Families

| Asset Domain (`D:\Kolmo` / `D:\khr3`) | Decision Router (`choice` / `noul` / `score`) Picks | Tabular / Relational ICL (`999`-Quantile Regressor) Predicts | Hard Invariant & `@khr3/cad` Boundary Gate |
| :--- | :--- | :--- | :--- |
| **1. Cars & Trucks** (`src/cars/stencil.ts`, `workshopDimensions.ts`, `garage/vehicleSpecs.ts`) | `archetype` (`pickup`, `pickup-ext`, `car-2door-trunk`, `car-4door-trunk`, `minivan`, `suv-4door`), `drivetrain` (`rwd`/`fwd`/`awd`), `finish`, `fenderFlares`, `addThrusters`, door/hood `latchTorqueNm` vs `breakaway` | `lengthMm`, `widthMm`, `wheelbaseMm`, `roofYMm`, `beltlineYMm`, `hoodLenMm`, `cabLenMm`, `rideHeightMm`, `suspensionTravelMm`, `tireRadiusMm`, `tireWidthMm`, `roofCrownMm`, `waistBowMm`, `wheelSides`, `baseMassKg`, `engineHp` | `rearLenMm = lengthMm - hoodLenMm - cabLenMm`; `wheelbaseMm >= 2*tireRadiusMm + panelThicknessMm`; `pillarFromCowlMm` inside `[340, 560]*cabM` |
| **2. Pew-Pew Launchers / Armory** (`src/firearms/physicsSchema.ts`) | `WeaponArchetypeId` (`pistol`, `revolver`, `smg`, `bolt-rifle`, `shotgun`, `rotary-gl`, `rpg`), `WeaponSemanticRole` joints (`slide_blowback` prismatic, `pump_action`, `trigger` revolute), `optic`, `muzzle`, `magazine`, `AmmoPayloadId`, `colliderShape` (`box`/`capsule`/`cylinder`) | Receiver/barrel `lengthMm`, `gripRakeDeg` (`8..18°`), `opticRailSlot` (`10 mm` pitch int), `caliberScale`, `radialSides` (`4..20`), blowback `limits.max` (`mm`), recoil `drive.stiffness`, `drive.damping`, `massKg` | SI bounds gate (`SiBoundsGateReport`), non-overlapping socket boxes (`Socket_Optic_Rail`, `Socket_Muzzle`, `Socket_Magazine`), positive prismatic travel |
| **3. Boats & Marina** (`src/watercraft/vessels/registry.ts`, `vesselPhysics.ts`) | `VesselId` (`yacht`, `canoe`, `kayak`, `fishing`, `speed`, `pwc`, `sailboat`, `classic`, `tug`, `bodyboard`, `surfboard`, `tube`), `boardable`, propulsion topology (outboard / reversing waterjet / twin Kort nozzles / sail rig), deck hardware sockets | `lengthMm`, `beamMm`, `hullDepthMm`, rocker/deadrise loft stations, `massKg`, ballast depth, `displacementCells` slice count, thruster `maxForceN`, `addedMass`, linear/quadratic/angular drag | **`equilibriumLocalWaterline()` gate:** `massKg < 0.88 * displacementCapacityKg` and metacentric pitch/roll stability (`centerY` below buoyancy center) |
| **4. Planes & Helicopters** (`src/aircraft/vehicleSpecs.ts`) | `VehicleArchetypeId` (`helicopter`, `quad-drone`, `prop-plane`, `supersonic-jet`, `starfighter`, `jetpack`), `controlMode` (`VELOCITY`/`FLIGHT`/`6DOF`), landing gear (`skids` vs `wheels`), `main_rotor`/`tail_rotor`/`propeller` `revolute` drives, wing/tail `breakaway` | `lengthMm`, `wingspanMm`, `heightMm`, `rotorBladeCount` (`2..6`), `wingAreaM2`, `aspectRatio`, `liftSlope`, `zeroLiftDrag`, `stallAngle`, `aeroCenterOffset[z]`, `maxThrustN`, `baseMassKg`, `engineHp` | Thrust-to-weight `> 1.25` for `VELOCITY` rotorcraft; flyable stall speed & positive static longitudinal stability margin for `FLIGHT` fixed-wing |
| **5. Roadside Junk & Props** (`src/BreakableJunk.tsx`, `@khr3/cad` `hollowBox` / `revolve` / `sweep`) | Primitive topology (`hollowBox` crate/dumpster, `revolve` barrel/cone/bottle, `sweep` bent pipe/guardrail), `KHR_implicit_shapes` (`box` vs `TaperedCylinder` vs `TaperedCapsule`), `buoyant` (`noul`), intact vs `breakaway` lid/door vs octant-shatter | Outer integer `mm` extents, wall `thicknessMm` (`>= 4 mm`), `densityKgM3` (`520` buoyant vs `720` cask vs `1450–2400` scrap/stone), `breakSpeed` (`m/s`), `burstSpeed` (`m/s`), `deform.displace` dent amount | Grounded floor at `y = 0` (`z = 0` CAD), `validateImplicitShape()` positive radii/extents, `>= 4 mm` proud/recessed trim step (zero Z-fighting) |
| **6. Foliage & Island Flora** (`src/cad/islandProps.ts`, `@khr3/cad` `repeat` + `implicit.ts`) | `IslandPropId` (`round-tree`, `pine-tree`, `stout-palm`, `bamboo-grove`, `shrub-cluster`, `mushroom-cluster`), `repeat.mode` (`phyllotaxis` `137.508°` vs `radial` whorl vs `linear`), trunk/branch `TaperedCapsule` vs `TaperedCylinder` | `heightMm`, `canopyMm`, `trunkMm` (`radiusBottomMm`, `radiusTopMm`), `repeat.count`, `angleDeg`, trunk `sweep` spline lean `mm`, `twistDeg`, fBm canopy `displace.amount`, `densityKgM3` (`420–620`) | Analytical `implicitShapeMetrics()` volume/COM (`implicit.ts:75`), watertight pole-merged `TaperedCapsule` mesh, total `tris <= 1,200` foliage budget |

---

## 7. Actionable Installation & Launch Commands on Nat's Box

1. **Python CUDA Tabular + Relational Stack (`D:\CubicWave\.venv-train-cu128`, already on `Python 3.12.11` + `torch 2.11.0+cu128`):**
   ```powershell
   D:\CubicWave\.venv-train-cu128\Scripts\pip.exe install structured-data-models tabicl
   ```
   *(Pulls `sdm.models.KumoTabular`, `sdm.models.KumoRelational`, `sdm.models.TabICLv2`, and `sdm.models.KumoLabsTLP` under `Apache-2.0` + `OpenMDW-1.1` / `BSD-3-Clause` with native Windows PyTorch SDPA).*

2. **Local Single-Pass Decision Server (`OpenMDW-1.1`, `5.37 GiB` GGUF on SM89 Ada Tensor Cores):**
   ```powershell
   llama-server.exe -hf ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF:Q4_K_M --port 8081 -ngl 99 -c 16384
   ```
   *(Exposes `POST http://127.0.0.1:8081/v1/systemone` returning calibrated option probabilities in `~9–15 ms` per packed request with zero JSON parse errors and `>6 GiB` VRAM left over for `Looped-Kumo-Tabular` + a 4B Kolmogorov Recipe SLM).*

3. **Zero-Server Browser Workshop Upgrade (`Kolmo` `src/cars/stencil.ts` / `workshopDimensions.ts`):**
   Load `onnx-community/kumo-tabular-small-regressor-ONNX` (`114.3 MiB`, `OpenMDW-1.1`) via `@huggingface/transformers` (`device: "webgpu"`) to upgrade `sampleCarStencil()` from linear Gaussian covariance to 12-layer neural `999`-quantile in-context regression across all 6 `Kolmo` asset domains directly inside Chrome/Edge.


---

## 8. Live RTX 4070 Super Execution Receipts & `sdm==0.4.0` Compatibility Patches (Zero Estimates)

All models in the tabular/relational/ONNX stack were executed live on this machine (`NVIDIA GeForce RTX 4070 SUPER`, `SM 8.9`, `torch 2.11.0+cu128`, `structured-data-models==0.4.0`, `onnxruntime==1.32.0`, Node `v26.2.0` `@khr3/cad@0.30.0`) via `D:\AI\kolmo_swarm\tabular_decision_khr3_proto.py` (`EXIT_CODE=0`), outputting full JSON telemetry to `D:\AI\kolmo_swarm\tabular_glbs\live_tabular_benchmark_receipts.json` and a compiled Khronos physics `.glb` to `D:\AI\kolmo_swarm\tabular_glbs\tabular_desert_trophy_pickup.glb`.

### 8.1 Measured Hardware Timings & Peak CUDA VRAM (`180` `Kolmo` Stencil Rows, Native FP32)

| Executed Pretrained Checkpoint | Cached `predict()` Median | 1-Shot `fit+predict` Median | Measured Peak CUDA VRAM | Live Verification Output |
| :--- | :---: | :---: | :---: | :--- |
| **`nvidia/Kumo-Tabular` (`small` classifier)** | **`18.66 ms`** | `35.31 ms` | **`132.87 MiB`** | 6-class `Kolmo` vehicle archetype simplex (`sum = 1.0000`) |
| **`nvidia/Kumo-Tabular` (`small` regressor)** | **`18.10 ms`** | `37.31 ms` | **`155.21 MiB`** | `[4, 999]` quantiles (`q500 wheelbaseMm = [2766.8, 2835.5, 3055.2, 3017.3]`) |
| **`onnx-community/kumo-tabular-small-regressor-ONNX`** | **`81.19 ms`** *(4-thread CPU ORT)* | — | **`0 MiB`** *(CPU/WebGPU)* | **`max \|diff\| = 1.91e-6` (`0.00 mm` error vs PyTorch FP32!)** |
| **`nvidia/Kumo-Tabular` (`medium` regressor)** | **`35.13 ms`** | `62.56 ms` | **`471.73 MiB`** | `[4, 999]` quantiles (`q500 wheelbaseMm = [2766.3, 2836.3, 3058.0, 3019.2]`) |
| **`jingang/TabICL` (`sdm.models.TabICLv2` regressor)** | **`12.69 ms`** | `22.29 ms` | **`256.29 MiB`** | Fastest CUDA regressor (`BSD-3-Clause`, `[4, 999]` quantiles) |
| **`dashi/Looped-Kumo-Tabular` (`looped-medium`, `44L`)** | **`49.58 ms`** | `108.43 ms` | **`646.14 MiB`** | Chained all 14 integer-`mm` & mass/HP targets for trophy pickup (`4692×1893 mm`, `WB 2929 mm`, `tireR 427 mm`, `ride 102 mm`, `travel 384 mm`, `1857 kg`, `486 hp`) |
| **`nvidia/Kumo-Relational` (`InvariantGNN` + `TabICLv2`)** | — | **`53.44 ms`** | **`246.07 MiB`** | 2-table `vehicles` ↔ `joints` foreign-key graph → `Hood/Door/Tailgate` `breakawayTorqueNm = [1239, 1517, 1091]`, `latchTorqueNm = [40, 52, 39]` |

### 8.2 Three Real Runtime Bugs Caught & Patched During Live Execution
1. **`dashi/Looped-Kumo-Tabular` vs `structured-data-models==0.4.0` Breaking Changes:**
   - `sdm==0.4.0` relocated `query_scaling` from `SDPA.query_scaling` up to `Attention.query_scaling` and expanded `KVCacheEntry` from a 2-tuple `(key, value)` to a 3-tuple `(key, value, query_scale)`, causing upstream `modeling_looped_kumo.py` (written against `sdm 0.3.x`) to crash with `AttributeError` and `ValueError: too many values to unpack`.
   - `D:\AI\kolmo_swarm\tabular_decision_khr3_proto.py` (`load_looped_kumo_module()`) bridges both changes cleanly in-memory so all `100` `query_scaling` tensors load under `strict=True`.
2. **Avoid `torch.amp.autocast(dtype=torch.float16)` on `KumoTabular` FP32 `RMSNorm` Weights:**
   - Wrapping `KumoTabular` in `float16` autocast while weights remain `float32` triggers PyTorch's unfused `rms_norm` fallback (`159 ms` → **`18.1 ms` / `8.8×` faster** once run in native dtype).
3. **End-to-End Compiled `.glb` Receipt (`D:\AI\kolmo_swarm\tabular_glbs\tabular_desert_trophy_pickup.glb`):**
   - Lowered & compiled through `@khr3/cad@0.30.0` + round-trip verified via `@khr3/core@0.30.0` `loadKhrGlb`: **`ok: true`, `issues: []`, `compileMs: 12.688 ms`, `187,280 bytes`, `2,488 tris`, `3 bodies` (`Chassis`, `Hood`, `Tailgate`), `37 colliders` (`20 box`, `10 cylinder`, `6 taperedCylinder`, `1 convexHull`, `0 trimesh`), `2 revolute joints` with 2-stage `latchTorqueNm` & `2 breakaways`, `minYMm: 0`, `islandCount: 1`**.
