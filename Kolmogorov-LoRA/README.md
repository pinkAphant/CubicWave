# Kolmogorov local image factory

CubicWave generates its architecture, people, vehicle, and Sand3D material studies locally with Draw Things and the three paid **Krea 2** LoRAs. The wrapper forces local inference, selects the correct weight, fixes the seed for repeatable proofs, and writes a receipt for every image.

## Model & dataset facts (source of truth)

- **Training base:** **Krea 2 RAW** (undistilled open-weights text-to-image base) via `fal-ai/krea-2-trainer` (`train.py`, 1000 steps, 1024×1024). Not FLUX, not Krea 3 (Krea 3 is an image-editing model).
- **Local inference base:** **Krea 2 Turbo** (`local/models/krea_2_turbo_q6p.ckpt`, 6-bit quantized, 8 steps, CFG 1, LoRA weight 0.85) in Draw Things with `qwen_3_vl_4b_q8p.ckpt` and `qwen_image_vae_f16.ckpt`.
- **Training datasets:** Round 1 source pairs live in `LoRAs/round1/{car,person,world}/`. Round 2 curated exports and `.zip` archives live in `LoRAs/round2/`.

## What is installed

- Native Draw Things CLI `v26.1128.0`: `local/bin/draw-things-cli`
- Krea 2 Turbo 6-bit: `local/models/krea_2_turbo_q6p.ckpt`
- Architecture LoRA: `local/loras/kolmogorov_architecture.safetensors`
- People LoRA: `local/loras/kolmogorov_people.safetensors`
- Vehicle LoRA: `local/loras/kolmogorov_vehicles.safetensors`
- Prompt presets: `presets.json`

The 6-bit Turbo checkpoint is the working choice for the 32 GB M1 Pro. The LoRAs were trained on Krea 2 RAW and are applied to Turbo for 8-step inference. Every preset uses 1024 × 1024 output, CFG 1, and LoRA weight 0.85.

## Rebuild the local installation

Run from the CubicWave root:

```bash
mkdir -p Kolmogorov-LoRA/local/bin Kolmogorov-LoRA/local/models
curl --fail --location --continue-at - \
  "https://github.com/drawthingsai/draw-things-community/releases/download/v26.1128.0/draw-things-cli" \
  -o Kolmogorov-LoRA/local/bin/draw-things-cli
chmod +x Kolmogorov-LoRA/local/bin/draw-things-cli
xattr -d com.apple.quarantine Kolmogorov-LoRA/local/bin/draw-things-cli 2>/dev/null || true
shasum -a 256 Kolmogorov-LoRA/local/bin/draw-things-cli
```

The official release checksum is `6e29cdde08ccd07d29b429caf09d5178a5b3d4db30253a680c74ba95f76cc2b3`.

Download the paid weights from their existing training receipts, then fetch the base model and its companions:

```bash
python3 tools/kolmogorov_generate.py download-weights
python3 tools/kolmogorov_generate.py ensure-model
python3 tools/kolmogorov_generate.py doctor
```

`doctor` prints `"ready": true` when the CLI, base checkpoint, and all three LoRAs are present. Large local binaries and paid weights are gitignored; presets, scripts, receipts, and approved renders remain project assets.

## Generate proof images

```bash
python3 tools/kolmogorov_generate.py generate architecture \
  --output renders/kolmogorov/architecture.png
python3 tools/kolmogorov_generate.py generate person \
  --output renders/kolmogorov/person.png
python3 tools/kolmogorov_generate.py generate vehicle \
  --output renders/kolmogorov/vehicle.png
```

Use a custom prompt while retaining the preset's model, LoRA, sampling, and seed:

```bash
python3 tools/kolmogorov_generate.py generate architecture \
  --prompt "A cheerful C12 roadside diner with an equilateral plaza, low-poly game screenshot, bright clear daylight" \
  --output renders/kolmogorov/diner.png
```

Receipts land in `renders/kolmogorov/receipts/` by default. Each records the prompt, seed, model, LoRA, full command, and output SHA-256.

## Make a Sand3D material skin

Generate the material study with the architecture LoRA, then finish it as a seamless tile:

```bash
python3 tools/kolmogorov_generate.py generate texture_sandstone \
  --output renders/kolmogorov/texture_sandstone.png
python3 tools/kolmogorov_texture.py \
  renders/kolmogorov/texture_sandstone.png \
  out/textures/kolmogorov/sandstone.png \
  --receipt renders/kolmogorov/receipts/texture_sandstone.json
```

The finisher center-crops the approved study, creates seamless mirrored quadrants, writes a 512 × 512 PNG, and updates `out/textures/kolmogorov/manifest.json`. The material contract is `nearest` sampling, `REPEAT` wrapping, 512 px per metre, and one UV unit per metre. Source and output hashes plus generation provenance travel with the material.

`texture_painted_metal` is also included. Add new material presets to `Kolmogorov-LoRA/presets.json` using deck `world`; use `people` for characters and `cars` for vehicles.

## AFK Night Factory, Arena Voter & Round-2 LoRA Training

1. **Batch-generate raw + RGB555 Bayer-dithered pairs locally** (writes into `renders/night_factory/`, resumable, always pass an **absolute** `--out` path):

```bash
python3 tools/kolmogorov_night_factory.py \
  --out /Users/nate/Documents/GitHub/CubicWave/renders/night_factory \
  --backend local \
  --size 512 \
  --limit 30
```

2. **Vote & export Round-2 `.zip` bundles in Arena Voter** (scans `renders/night_factory/receipts/`, saves votes to `renders/night_factory/votes.json`, and exports `keep` / `superlike` winners + captions into `LoRAs/round2/{cars,people,world}` + `.zip`):

```bash
python3 tools/arena_server.py --port 8790
# Open http://127.0.0.1:8790 -> filter mode (e.g. tpose_065) -> vote -> Export Round-2
```

3. **Optional 4-Grid Riff Studio** (Vertex AI Nano Banana 2 riffing + voting + Round-2 builder):

```bash
uv run --with "google-genai>=1.0.0" --with pillow --with fal-client python3 tools/riff_studio.py --port 8795
# Open http://127.0.0.1:8795
```

4. **Train a Round-2 / Round-3 LoRA from the exported `.zip`** (`fal-ai/krea-2-trainer`), then convert `.safetensors` → Draw Things `.ckpt` via `tools/flip_krea2_lora.py` (or `kolmogorov_generate.py`):

```bash
FAL_KEY=... python3 Kolmogorov-LoRA/train.py person --zip LoRAs/round2/people.zip --tag round2
```

## Verify the workflow

```bash
python3 -m unittest tools/test_kolmogorov_generate.py tools/test_kolmogorov_texture.py
python3 -m py_compile tools/kolmogorov_generate.py tools/kolmogorov_texture.py
```
