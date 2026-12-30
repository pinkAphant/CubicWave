# `@khr3/dataset` (`v0.31.0`) — Unified `kolmo/v1` (`KhrCadDocument` JSON + YAML) & ESM Dataset, `<5 ms` Verifier & `$0` Kaggle / RTX 4070S QLoRA+RLVR Kit

## 1. Verified Dataset & Benchmark Metrics (`@khr3/{core,cad,c12}@0.31.0`)

| Metric | `kolmo/v1` Multi-Domain Corpus (`data_kolmo_v1/`) | Legacy ESM Corpus (`data/`) | Combined Unified Total |
| --- | --- | --- | --- |
| **Total 100%-Verified Rows (`reward === 1.0`)** | **`3,750` rows** (`100.0%` pass rate) | **`811` rows** (`100.0%` pass rate) | **`4,561` rows** |
| **Training Split (`train.jsonl`)** | **`3,319` rows** (`2,488` base asset IDs) | **`726` rows** | **`4,045` rows** |
| **Validation Split (`valid.jsonl`)** | **`431` rows** (`276` base asset IDs, **`0` base-ID leakage**) | **`85` rows** (`0` duplicate IDs) | **`516` rows** |
| **`trimesh` Colliders Emitted** | **`0`** (`59,915` `KHR_implicit_shapes` + `40,026` `convexHull`) | **`0`** | **`0`** |
| **Articulated `KHR_physics_rigid_bodies` Rows** | **`1,324` rows** (`2,450` revolute & prismatic joints) | **`262` rows** | **`1,586` rows** |
| **Socketed Rows (`ecctrl`, `Firearm`, `C12`, `Marine`, `Aviation`)** | **`824` rows** | — | **`824+` rows** |
| **Compile + `analyzeGeometry` + `.toGlb(true)` + `validateKhrGlb` Speed** | **`4.58 ms / asset`** (`218.2 assets/sec`, `286.9 MB` GLB verified) | **`2.83 ms / row`** (`2.98s` full `node --test`) | **`< 5 ms / asset`** |

### `data_kolmo_v1` Multi-Domain Source & Quarantine Receipt (`data_kolmo_v1/manifest.json`)
- **CubicWave Python `sand3d` Lowering (`sand3d_to_khr3.py`):** `3,057` standalone `.py` programs evaluated in `11.23s` (`272.3 assets/sec`) → **`2,728` lowered cleanly**, **`323` loudly quarantined as `quarantined_csg`** (`cut: 294`, `shell: 10`, `intersect: 8`, `hole: 7`, `pocket: 2`, `split: 2` — **zero silent boolean drops!**), `6` runtime errors, `19` mirrored `c12_*` duplicates deduplicated, `16` `armory`/`garage` stems upgraded to full dynamic-axle/socket salvaged versions, and **`2,687 / 2,693` (`99.78%`)** passing the Node `@khr3/cad@0.31.0` + `validateKhrGlb()` gate (`6` geometry/tri-budget outliers quarantined).
- **Salvaged Closed 2-Manifold Vehicles & Launchers:** **`27 / 27` (`100.0%`)** — `12 / 12` `garage/*.py` (recessed wheel arches, `perforated` window cutouts, 4 live `revolute` axles, `ecctrl` sockets) + `15 / 15` `armory/*.py` (`Firearm` sockets `Socket_Hand_R`, `Socket_Muzzle`, `Socket_Eject`, open-bore `annulus` barrels, articulated actions).
- **Facepunch-Rust C12 Structural & Separate Operable Inserts:** **`70 / 70` (`100.0%`)** — all `14` C12 structural + socket-insertable `DoorLeaf` / `WindowLeaf` / `Shutters` / `GarageDoor` / `DoubleDoor` / `LadderHatch` / `LadderHatchTriangle` templates across all `5` material tiers (`twig`, `wood`, `stone`, `sheet_metal`, `armored`).
- **Polyglot 6-Domain Archetypes & Integer-`mm` Parametric Variants:** **`966 / 966` (`100.0%`)** — `6` canonical archetypes + `960` integer-`mm` variations across `car` (`246` total), `launcher` (`177`), `boat` (`192`), `heli` (`166`), `junk` (`374`), and `foliage` (`248`), serialized across compact `kolmo/v1` YAML (`794` rows), `kolmo/v1` JSON (`242` rows), and `@khr3/cad@0.31.0` `KhrCadDocument` JSON (`2,714` rows).

---

## 2. Workspace Layout (`D:\khr3-dataset`)

- `package.json` — Linked to `@khr3/core@0.31.0`, `@khr3/cad@0.31.0`, `@khr3/c12@0.31.0`, and `three@0.188.0` (`../khr3`).
- `src/verify.mjs` — Headless `< 5 ms` `@khr3/*@0.31.0` verifier & RLVR reward scorer (`createKhrLoaderPlugin({ headlessTextures: true })` + `readScene()` + `validateKhrGlb()` + `compileCadDocument()` + `analyzeGeometry()`). Auto-detects `kolmo/v1` YAML, `kolmo/v1` JSON, `KhrCadDocument` JSON, and ESM `export function build(params = {})` in both programmatic calls and `--stdin` JSONL batch scoring.
- `src/kolmo_v1.mjs` — Self-contained zero-dependency `kolmo/v1` YAML parser (`parseKolmoYaml`), deterministic YAML serializer (`serializeKolmoYaml`), integer-`mm` → SI-meter `@khr3/cad@0.31.0` lowering (`lowerKolmoRecipe`), and `compileKolmoRecipe`.
- `src/esm_compat.mjs` & `src/contract.mjs` — Full `@khr3/cad@0.31.0` re-exports plus lossless `v0.20` imperative mesh helpers so all `811` existing ESM rows and `56` gold `programs/*.mjs` verify at `< 3 ms/row` on `@khr3/*@0.31.0`.
- `scripts/batch_convert_sand3d.py` & `scripts/build_kolmo_v1_corpus.mjs` — End-to-end builder for `data_kolmo_v1/{train.jsonl,valid.jsonl,manifest.json}`.
- `train/kaggle_qlora_khr3_cad.py` — TRL 1.19+ prompt-masked (`completion_only_loss=True`, `max_length=5120`) 16-bit LoRA / 4-bit NF4 QLoRA + `beta=0.04` Node-RLVR `GRPOTrainer` supporting `--format {kolmo-v1,esm,unified}` and architecture-aware hooks for `Qwen/Qwen3.5-2B`, `Qwen/Qwen2.5-Coder-3B-Instruct`, and `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`.
- `test/dataset.test.mjs` — Full `7/7` `node --test` verification suite covering `@khr3/*@0.31.0` contract speed, negative topology/collider traps, `56` gold ESM files, `811` ESM rows, `3,750` `kolmo/v1` rows (`0` base-ID leakage, `0` `trimesh`), and mixed-format `--stdin` RLVR batch scoring.

---

## 3. Copy-Paste Commands

### A. Run Full `@khr3/*@0.31.0` Verifier & Dataset Test Gate
```powershell
cd D:\khr3-dataset
node --test
```

### B. Rebuild Unified `3,750`-Row `data_kolmo_v1` Corpus
```powershell
cd D:\khr3-dataset
npm run build:kolmo-v1
```

### C. Dry-Run Python <-> Node `@khr3@0.31.0` RLVR Bridge (No GPU Required)
```powershell
cd D:\khr3-dataset
python train/kaggle_qlora_khr3_cad.py --dry-run
python train/kaggle_qlora_khr3_cad.py --format esm --dry-run
python train/kaggle_qlora_khr3_cad.py --format unified --model nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 --dry-run
```

### D. `$0` Kaggle `2x T4` (`32 GB` DDP 16-Bit LoRA) or Local RTX 4070 Super / WSL2 QLoRA SFT + GRPO
```bash
# 1. Kaggle 2x T4 (32 GB VRAM): Unquantized 16-bit LoRA on Qwen/Qwen3.5-2B (or Qwen/Qwen2.5-Coder-3B-Instruct)
torchrun --nproc_per_node=2 train/kaggle_qlora_khr3_cad.py \
  --format kolmo-v1 \
  --model Qwen/Qwen3.5-2B \
  --precision-mode lora-16bit \
  --sharding ddp \
  --output-dir outputs/khr3-qwen35-2b-kolmo-v1 \
  --mode sft \
  --epochs 3 \
  --batch-size 2 \
  --grad-accum 4

# 2. Local RTX 4070 Super in WSL2 Ubuntu-24.04 (Linux Triton `fla`): 4-bit NF4 QLoRA on Dory2.0-4B-BF16
#    (Targets `.*\.mixer\.(q|k|v|o|a|b|z|out|up|down)_proj$` to preserve rank-256 `loop_conditioning`!)
python train/kaggle_qlora_khr3_cad.py \
  --format kolmo-v1 \
  --model nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 \
  --precision-mode qlora-4bit \
  --sharding single \
  --output-dir outputs/khr3-dory2-4b-kolmo-v1 \
  --mode sft \
  --epochs 3 \
  --batch-size 1 \
  --grad-accum 16

# 3. Optional Stage-2 Online RLVR / GRPO against <5 ms Node @khr3@0.31.0 GLB verifier
python train/kaggle_qlora_khr3_cad.py \
  --format kolmo-v1 \
  --model outputs/khr3-qwen35-2b-kolmo-v1 \
  --output-dir outputs/khr3-qwen35-2b-kolmo-v1 \
  --mode grpo \
  --grpo-generations 4 \
  --grpo-steps 200
```
