# Windows 11 + RTX 4070 Super — Master Work Roster

**Target Rig:** Windows 11 · **RTX 4070 Super (12 GB GDDR6X, ~504 GB/s)** · **64 GB DDR5 RAM** · **Ryzen 9800X3D**  
**Partner Rig:** MacBook Pro (M1 Pro, 32 GB) running `CubicWave` curation, `.venv-sand3d` Blender compilation, and Khronos glTF validation over Private LAN.

This roster turns the 4070 Super into two zero-token-cost factories (never run both in VRAM at the same time):

1. **Image & Texture Factory (FAL / Krea-2 Kolmogorov LoRAs: Round 2 → Round 3)** — 10–25 s/img at `1024×1024` on CUDA vs. 325–390 s on the M1 Pro.
2. **24/7 Local 3D Factory (`cubicwave-sand3d-7b-v4`, `Q8_0` GGUF, ~8.1 GB)** — 100% VRAM-resident on the 4070 Super at ~70–95 tok/s, grinding `docs/metropolis-work-orders/master_queue.jsonl` (1,000+ pieces) with max 4 attempts/piece and automatic escalation of failures into `out_sand3d_hf/failed_for_hero_queue.jsonl`.

> **Terminal Tags Used Below:** `[WIN 4070S]` = Windows 11 PowerShell in your `CubicWave` repo root · `[MAC]` = macOS zsh in `/Users/nate/Documents/GitHub/CubicWave`.

---

## Section 1 — Exact Current State of `LoRAs/round1/` & `LoRAs/round2/` + Dataset-Gap Analysis

Audited directly from disk across `LoRAs/round1/`, `LoRAs/round2/`, `Kolmogorov-LoRA/weights/`, `renders/night_factory/`, and `renders/riff_studio/`.

### 1.1 Verified Inventory on Disk

#### Round 1 Gold Anchors (`LoRAs/round1/` — ALL `1024×1024` PNG + TXT)

| Deck (`round1/` subdir) | `train.py` Target | Paired `.png` + `.txt` | Native Resolution | Trained Weight Receipt (`Kolmogorov-LoRA/weights/`) | Weight Size |
|---|---|---:|---|---|---:|
| `LoRAs/round1/car/` | `vehicle` | **13** | `1024×1024` | `vehicle-1000steps-1024.result.json` (`1000` steps, `lr=0.0005`) | `234,677,352` B |
| `LoRAs/round1/person/` | `person` | **14** | `1024×1024` | `person-1000steps-1024.result.json` (`1000` steps, `lr=0.0005`) | `234,677,352` B |
| `LoRAs/round1/world/` | `landscape` | **13** | `1024×1024` | `landscape-1000steps-1024.result.json` (`1000` steps, `lr=0.0005`) | `234,677,352` B |
| **Total Round 1** | — | **40** | `1024×1024` | **3 trained LoRAs** (`Kolmogorov-LoRA/local/loras/kolmogorov_*.safetensors`) | **704 MB total** |

#### Round 2 Exported Bundles (`LoRAs/round2/` — Exported, NOT YET TRAINED!)

`Kolmogorov-LoRA/weights/` still holds **only the 3 Round-1 receipts**. The Round-2 folders and `.zip`s in `LoRAs/round2/` (`LoRAs/round2/round2_manifest.json`) are staged and ready, with these exact counts:

| Deck (`round2/` subdir) | Total Pairs | R1 Anchors (`1024×1024`) | R2 Arena Winners (`512×512`) | Unique R2 Jobs | Raw + RGB555 Twin Dupes | Unique R2 Archetypes | Exported `.zip` (size) |
|---|---:|---:|---:|---:|---:|---:|---|
| `LoRAs/round2/cars/` | **97** | 13 | 84 (`43` normal, `41` grungy) | **47** | **37** | **24** (of 45 manifest vehicles) | `LoRAs/round2/kolmogorov-vehicle-round2.zip` (`47.5 MB`) |
| `LoRAs/round2/people/` | **183** | 14 | 169 (`66` normal, `63` grungy, `40` `tpose_065`) | **109** | **60** | **60** (`23` ppl, `15` crd, `22` tpose) | `LoRAs/round2/kolmogorov-person-round2.zip` (`74.7 MB`) |
| `LoRAs/round2/world/` | **150** | 13 | 137 (`70` normal, `67` grungy) | **86** | **51** | **35** (`23` places, `12` bird's-eye streets) | `LoRAs/round2/kolmogorov-landscape-round2.zip` (`67.2 MB`) |
| **Total Round 2** | **430** | **40** (`1024px`) | **390** (`512px`) | **242** | **148** | **119** | **3 zips (`189.4 MB`)** |

#### Live Factory Queue & Voting State

- **`renders/night_factory/status.json`**: Stopped on Mac at `current_index_in_pass: 240 / 450` (cycles 1–24 of 45, `512×512`, `avg_sec_per_image: 115.0s`), leaving **210 manifest jobs (cycles 25–45)** unrendered.
- **`renders/night_factory/receipts/` & `votes.json`**: `269` receipts on disk; `534` voted variant entries (`141` superlike, `249` keep, `144` drop).
- **`renders/riff_studio/state.json`**: `1` batch (`4` unvoted `world` tiles) — Nano Banana 2 `1024×1024` riffing has not yet been tapped for Round-2/3 gap-filling.

### 1.2 Three Critical Dataset Traps Caught Before Training

1. **512 px Resolution Debt (`390 / 430` Round-2 pairs are `512×512`):**
   - `Kolmogorov-LoRA/train.py` only accepts `--resolution 768` or `--resolution 1024`. Feeding 90% `512×512` renders into a `--resolution 1024` Krea-2 RAW run bakes in 2× upscale softness.
   - **Fix:** If training Round 2 immediately from existing zips, pass `--resolution 768` as a fast stepping-stone checkpoint. For **Round 3 mastery (`--resolution 1024`)**, generate ALL new packs natively at **`1024×1024`** on the RTX 4070 Super + Riff Studio (`tools/riff_studio.py` already normalizes to `1024×1024`).
2. **148 Raw + RGB555 Twin Duplicates Inside `LoRAs/round2/`:**
   - Direct Arena export (`tools/arena_server.py`) kept **both** `__raw` and `__rgb555` copies of the exact same render whenever both were voted `keep`/`superlike` (`37` cars + `60` people + `51` world = `148` duplicate compositions). That overweights repeated compositions 2× during LoRA training.
   - **Fix:** Re-export via Riff Studio's **Export Merged Round-2** (`tools/riff_studio.py` `/api/export-round2`, which runs `dedupe_arena_pairs=True`, keeping only your preferred variant per `pair_id`) BEFORE running `Kolmogorov-LoRA/train.py`!
3. **21 / 45 Night Factory Vehicles Never Rendered (Cycles 25–45):**
   - Because Mac Night Factory stopped at cycle 24, `cars` is missing 21 already-authored prompts in `tools/night_factory_manifest.json`:
     `veh_suv_boxy_offroad`, `veh_taco_food_truck`, `veh_ice_cream_van`, `veh_postal_mail_truck`, `veh_armored_cash_van`, `veh_cement_mixer_drum`, `veh_street_sweeper_mini`, `veh_forklift_yard`, `veh_excavator_crawler`, `veh_bulldozer_crawler`, `veh_farm_tractor_red`, `veh_dune_buggy_scrap`, `veh_limo_stretch_90s`, `veh_lowrider_classic`, `veh_fuel_tanker_semi`, `veh_snowplow_salt_truck`, `veh_camper_rv_80s`, `veh_sportbike_90s`, `veh_delivery_moped`, `veh_bmx_street_bike`, `veh_monster_pickup`.

### 1.3 Deck-by-Deck Gap List (GTA III / The Long Drive / Rust / Shinobi / Enterable-Interiors Mastery)

| Deck | What It Already Nails | Hard Gaps Blocking Round 2 → Round 3 Mastery | Target New `1024×1024` Pairs |
|---|---|---|---|
| **`world`** (`landscape`) | Urban brick storefronts with recessed doorways (`23` commercial exteriors), bird's-eye gridlock streets (`12`), overpasses, container port, desert highway gas station. | **1. Rambler exteriors & wood-paneled basements:** `0` suburban mid-century ramblers/ranch houses, split-levels, cul-de-sacs, backyard sheds, or cinderblock/wood-paneled basements.<br>**2. Furnished residential interiors:** Only `1` interior in the entire 150-image deck (`r1_land-base-room`, a scrap shack). Missing furnished living rooms, kitchens, bedrooms, bathrooms, hallways.<br>**3. Walk-in commercial/industrial interiors:** Storefronts are all exterior shots. Missing inside-looking-around bodega aisles, deli counters, mechanic garage lift bays, diner booths, dive-bar interiors, laundromats.<br>**4. Civic monuments & hero statues:** `0` bronze/stone statues, civic plazas, fountains (only 1 medieval fountain in R1), memorials, obelisks, park pavilions.<br>**5. Low-poly wildlife:** `0` pigeons, stray dogs, alley cats, raccoons, deer, bears, gulls, cows, horses.<br>**6. Clutter, plushies & instruments:** `0` tabletop/bedroom/workshop joy (CRT TVs, game consoles, guitars, synths, drum kits, plush toys, vinyl crates, toolboxes, potted plants).<br>**7. Cobblestone roads & seamless material sheets:** `0` cobblestone streets/alleys and `0` orthographic seamless texture sheets (brick, cobblestone, cracked asphalt, corrugated tin, wood planks, diner tile, basement block) despite `tools/kolmogorov_texture.py` + `Kolmogorov-LoRA/presets.json` supporting them!<br>**8. Shinobi vertical traversal spaces:** `0` stepped pagodas, timber eaves, neon back-alley fire-escape catwalks, rooftop parkour vistas. | **+80–110** curated `1024px` pairs |
| **`cars`** (`vehicle`) | Clean 3/4 exteriors of 24 municipal, work, and street vehicles (taxis, cruisers, ambulances, firetrucks, Zamboni, step van, kei truck, muscle coupe, semi rig, buses). | **1. Real openable car interiors (CRITICAL for *The Long Drive* + `khr-moving-parts`):** `0` driver-seat dashboard/steering-wheel cockpit POVs, `0` open-door 3/4 views showing bucket seats/shifter/door cards, `0` close-up popped-hood engine bays (V8/I4 block, radiator, battery), `0` open trunks with spare tire/crates, `0` open cargo-van/box-truck interiors.<br>**2. Missing 21 Night Factory vehicles** (cycles 25–45 listed above: food truck, RV camper, mopeds, sportbike, BMX, excavators, cement mixer, armored van, lowrider, snowplow, monster pickup).<br>**3. Rusty mismatched-panel beaters & non-road craft:** *Long Drive*-style sun-baked sedans with mismatched doors + roof racks, camper trailers, harbor tugboat / rusty skiff, commuter subway/trolley railcar. | **+55–75** curated `1024px` pairs |
| **`people`** (`person`) | Strongest existing volume (`60` archetypes): 40 clean `tpose_065` NPCs, A-pose/T-pose workers, candid shopkeepers, and 15 dense urban/transit/arcade crowds. | **1. Shinobi / agile rooftop-runner silhouettes:** Wrapped scarves, hooded street-ninja rigs, crouched/sprint/wall-vault athletic poses.<br>**2. Seated driving & interior-inhabiting poses:** Driver seated gripping steering wheel inside a car cab, mechanic leaning into an open engine bay, resident seated on a rambler couch, clerk behind a bodega counter.<br>**3. Clean multi-view ortho turnarounds:** Front + side + back rigging sheets on flat neutral grey (currently only `r1_ppl-desert-wanderer-back` shows a rear view).<br>**4. Companion wildlife with characters:** Dog walker, bodega clerk with counter cat, park bench pigeon feeder. | **+35–50** curated `1024px` pairs |

---

## Section 2 — Step-by-Step Windows 11 4070 Super Image & LoRA Upgrade Roster

### Step 2.1 — Bootstrap Windows 11 Worker (`setup-worker.ps1`)

Open **Administrator PowerShell** in your cloned `CubicWave` repo root (`[WIN 4070S]`):

```powershell
# [WIN 4070S — Admin PowerShell]
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\windows11-nvidia-box\setup-worker.ps1
```

Optional verified switches on `windows11-nvidia-box/setup-worker.ps1`:
- `-SkipComfyUI` — set up Git, Python 3.12, `uv`, Ollama LAN (`0.0.0.0:11434`), Private-only firewall (`11434`, `8188`, `8080`), and LoRA download/flip first.
- `-SkipModelPulls` — skip default starter Ollama model pulls so you can jump straight to `cubicwave-sand3d-7b-v4`.
- `-ComfyDir "C:\AI\ComfyUI"` — override ComfyUI install directory (default `C:\AI\ComfyUI`).

Write down the Windows LAN IPv4 printed at Step 9 (referred to as `<WIN_IP>` below).

### Step 2.2 — Download Paid Krea-2 LoRAs + Mandatory Key Flip

`fal-ai/krea-2-trainer` saves tensors under `base_model.model.blocks.*`. ComfyUI silently loads **0 keys** unless flipped to `diffusion_model.blocks.*`, and Diffusers `Krea2Pipeline` requires `transformer.blocks.*`.

```powershell
# [WIN 4070S] Run from CubicWave repo root
python tools/kolmogorov_generate.py download-weights
python tools/flip_krea2_lora.py --all
```

Verify exact sizes (`234,677,352` bytes for each raw paid weight) and flipped prefixes:

```powershell
# [WIN 4070S] Verify byte-exact receipts + flipped headers
Get-ChildItem Kolmogorov-LoRA\local\loras\*.safetensors | Format-Table Name, Length
python tools/flip_krea2_lora.py --inspect Kolmogorov-LoRA\local\loras\kolmogorov_architecture_comfyui.safetensors
python tools/flip_krea2_lora.py --inspect Kolmogorov-LoRA\local\loras\kolmogorov_architecture_diffusers.safetensors
```

Expected outputs in `Kolmogorov-LoRA/local/loras/`:
- `kolmogorov_architecture_{comfyui,diffusers}.safetensors` (`world` deck)
- `kolmogorov_people_{comfyui,diffusers}.safetensors` (`people` deck)
- `kolmogorov_vehicles_{comfyui,diffusers}.safetensors` (`cars` deck)
- Plus Draw Things SQLite sidecars `Kolmogorov-LoRA/local/models/kolmogorov_{architecture,people,vehicles}.ckpt` (if running on Mac too).

### Step 2.3 — High-Speed CUDA Generation on the 4070 Super (10–25 s/img vs. 325–390 s on Mac)

> **VRAM Rule:** Before launching CUDA image gen, unload any Ollama LLM first (`ollama stop cubicwave-sand3d`) so Krea-2 Turbo gets the full 12 GB VRAM.

#### Path A — Headless CUDA Batch Factory (`tools/kolmogorov_blitz.py`) — Fastest & Zero GUI

Install a dedicated CUDA venv once (`[WIN 4070S]`):

```powershell
# [WIN 4070S] One-time Diffusers CUDA venv for kolmogorov_blitz.py
uv venv .venv-krea-cuda --python 3.12
uv pip install --python .venv-krea-cuda\Scripts\python.exe torch torchvision --index-url https://download.pytorch.org/whl/cu126
uv pip install --python .venv-krea-cuda\Scripts\python.exe diffusers transformers accelerate peft safetensors pillow huggingface_hub
```

Dry-run first (prints exact count + 4070S time estimate, spends $0), then run with **`--cpu-offload`** (mandatory on 12 GB VRAM + 64 GB RAM so the BF16 `krea/Krea-2-Turbo` transformer + Qwen 3 VL encoder never OOM):

```powershell
# [WIN 4070S] Dry-run existing blitz_manifest.json (cars + people + seamless textures at 1024px)
.venv-krea-cuda\Scripts\python.exe tools/kolmogorov_blitz.py --dry-run

# [WIN 4070S] Proof-test 1 vehicle at 1024x1024 (~14-20 seconds on 4070S!)
.venv-krea-cuda\Scripts\python.exe tools/kolmogorov_blitz.py `
  --backend cuda --cpu-offload --only car_taxi_checker --seeds-per-item 1 --max-minutes 0

# [WIN 4070S] Full local $0 batch over a custom Round-3 gap-fill manifest (unlimited time, resumable)
.venv-krea-cuda\Scripts\python.exe tools/kolmogorov_blitz.py `
  --backend cuda --cpu-offload `
  --manifest tools/blitz_round3_gaps.json `
  --out renders/kolmogorov_blitz_r3 `
  --size 1024 --lora-scale 0.95 --seeds-per-item 2 --max-minutes 0 --zip
```

> **Schema Gotcha (Verified in Code):** `tools/kolmogorov_night_factory.py` currently supports `--backend local` (macOS `draw-things-cli`) and `--backend fal` (cloud), and reads `tools/night_factory_manifest.json` (`jobs[*].job_id`). `tools/kolmogorov_blitz.py` runs `--backend cuda` and expects `tools/blitz_manifest.json` schema (`jobs[*].id`). **Do NOT pass `night_factory_manifest.json` directly into `kolmogorov_blitz.py`** — convert the unrendered cycles 25–45 (including the 21 missing vehicles!) into a blitz-compatible JSON in 1 second:

```powershell
# [WIN 4070S] Convert the 21 unrendered Night Factory vehicles (cycles 25-45, normal mode) into a 1024px CUDA blitz manifest
# Note: omit per-job "seed" so kolmogorov_blitz.py generates distinct seeds (base_seed + idx*100 + s) per variant!
python -c "import json, pathlib; nf = json.loads(pathlib.Path('tools/night_factory_manifest.json').read_text()); seen = set(); jobs = []; [jobs.append({'id': j['archetype_id'], 'deck': j['deck'], 'prompt': j['prompt']}) or seen.add(j['archetype_id']) for j in nf['jobs'] if j['cycle'] >= 25 and j['mode'] == 'normal' and j['deck'] == 'cars' and j['archetype_id'] not in seen]; pathlib.Path('tools/blitz_nf_missing21.json').write_text(json.dumps({'defaults': {'steps': 8, 'cfg': 1.0, 'lora_scale': 0.95, 'width': 1024, 'height': 1024, 'seeds_per_item': 2, 'base_seed': 62000, 'style_tail': ''}, 'jobs': jobs}, indent=2)); print('Wrote', len(jobs), 'unique missing vehicles')"

# [WIN 4070S] Render all 21 missing vehicles x 2 seeds (42 images) natively at 1024x1024 on the 4070S
.venv-krea-cuda\Scripts\python.exe tools/kolmogorov_blitz.py `
  --backend cuda --cpu-offload `
  --manifest tools/blitz_nf_missing21.json `
  --out renders/kolmogorov_blitz_missing21 `
  --max-minutes 0
```

#### Path B — ComfyUI LAN Server (`http://<WIN_IP>:8188`) — Interactive Prompt Tuning

Launch ComfyUI (`[WIN 4070S]`):

```powershell
# [WIN 4070S] Written by setup-worker.ps1 (copies *_comfyui.safetensors into C:\AI\ComfyUI\models\loras\)
C:\AI\ComfyUI\start-comfyui-lan.ps1
```

Verify from Mac (`[MAC]`):

```bash
# [MAC] Confirm ComfyUI LAN reachability & GPU stats
curl -s http://<WIN_IP>:8188/system_stats | python3 -m json.tool
```

Validated Krea-2 Turbo settings (from `Kolmogorov-LoRA/presets.json`):
- **Steps:** `8` · **CFG:** `1.0` · **LoRA Weight:** `0.85` (clean) to `1.05` (extra chunky/stylized) · **Resolution:** `1024×1024`
- **Mandatory Kolmo Style Tail** (keep at the end of every custom prompt or Krea-2 snaps back to photorealism):
  > `Low-poly real-time 3D game screenshot with blunt faceted geometry, dense chunky point-sampled pixel textures on every surface, hard aliased edges and bright clear light, zero fog.`

### Step 2.4 — Hardware RGB555 Bayer Dithering & Seamless Texture Tiles

`tools/rgb555_dither.py` is zero-dependency pure Python (faster when Pillow is installed) and runs on your Ryzen 9800X3D at ~0.2–0.5 s/image. Exact verified flags: `--pixel-step`, `--strength`, `--contrast`, `--crush`, `--matrix` (`4` or `8`), `--bits` (`4` or `5`).

```powershell
# [WIN 4070S] Single image — crisp Kolmo RGB555 pass (matches Night Factory "normal" mode)
python tools/rgb555_dither.py renders/kolmogorov_blitz/cars/car_taxi_checker_s42000.png `
  renders/kolmogorov_blitz/cars/car_taxi_checker_s42000_rgb555.png `
  --pixel-step 1 --strength 8.25 --contrast 1.0 --crush 0.0 --matrix 4 --bits 5

# [WIN 4070S] Single image — chunky heavy-dither pass (matches Night Factory "extra_dither_grungy" mode)
python tools/rgb555_dither.py renders/kolmogorov_blitz/cars/car_taxi_checker_s42000.png `
  renders/kolmogorov_blitz/cars/car_taxi_checker_s42000_crunch.png `
  --pixel-step 2 --strength 16.0 --contrast 1.0 --crush 0.0 --matrix 4 --bits 5

# [WIN 4070S] Batch-dither every raw PNG in a blitz folder into a twin *_rgb555 folder
Get-ChildItem renders\kolmogorov_blitz_r3 -Recurse -Filter *.png | Where-Object { $_.Name -notlike "*_rgb555.png" } | ForEach-Object {
    $dst = $_.FullName -replace "\.png$", "_rgb555.png"
    if (-not (Test-Path $dst)) {
        python tools/rgb555_dither.py $_.FullName $dst --pixel-step 1 --strength 8.25 --matrix 4 --bits 5
    }
}
```

For orthographic seamless material sheets (`world` deck), finish them into mirrored 512 px/m `nearest` + `REPEAT` Sand3D atlases with `tools/kolmogorov_texture.py`:

```bash
# [MAC or WIN 4070S] Finish an approved material sheet into out/textures/kolmogorov/<name>.png + manifest.json
python3 tools/kolmogorov_texture.py \
  renders/kolmogorov_blitz_r3/world/r3_tex_cobblestone_ortho_s75500.png \
  out/textures/kolmogorov/cobblestone_ortho.png \
  --size 512 \
  --receipt renders/kolmogorov_blitz_r3/world/r3_tex_cobblestone_ortho_s75500.json
```

### Step 2.5 — Curate, Riff & Deduplicate with Arena Voter (`:8790`) + Riff Studio (`:8795`)

1. **Arena Voter** (fast triage of Night Factory raw vs. RGB555 pairs in `renders/night_factory/receipts/`):
   ```bash
   # [MAC] Open http://127.0.0.1:8790
   python3 tools/arena_server.py --port 8790
   ```
2. **Nano Banana 2 Riff Studio** (4-grid `1024×1024` generation using Vertex AI `gemini-nano-banana-2.1` + Round-1 & superlike `--sref` style anchors, direct PNG drop/import, on-demand RGB555 crunch, **AND deduplicated Round-2 `.zip` export**):
   ```bash
   # [MAC] Open http://127.0.0.1:8795
   uv run --with "google-genai>=1.0.0" --with pillow --with fal-client \
     python3 tools/riff_studio.py --port 8795
   ```
   **Best-practice curation workflow:**
   - Use **Riff Studio** to rapidly riff 4-grids for hard-to-prompt gaps that Round-1 LoRAs have never seen (rambler interiors, wood-paneled basements, popped car engine bays, cobblestone alleys, plushies/instruments, low-poly wildlife, Shinobi rooftop runners), locking 2–3 Round-1 `--sref` anchors per deck so the Kolmo geometry/pixel-texture language stays 100% unified.
   - Drag-and-drop your best `1024×1024` 4070 Super CUDA renders directly into Riff Studio (or merge them into `LoRAs/round3/{cars,people,world}` with matching `.txt` captions).
   - Click **Export Round-2** inside **Riff Studio** (NOT Arena Voter!) so `dedupe_arena_pairs=True` strips all `148` raw/rgb555 twins and merges Round-1 anchors + deduped Arena winners + fresh `1024px` Riff Studio superlikes into clean zips:
     - `LoRAs/round2/kolmogorov-landscape-round2.zip`
     - `LoRAs/round2/kolmogorov-person-round2.zip`
     - `LoRAs/round2/kolmogorov-vehicle-round2.zip`

### Step 2.6 — Exact FAL Krea-2 Training Commands (`Kolmogorov-LoRA/train.py`)

Verified CLI signature of `Kolmogorov-LoRA/train.py`:
- Positional `name`: `landscape` (`world` deck) | `person` (`people` deck) | `vehicle` (`cars` deck)
- Flags: `--zip <path>`, `--tag <suffix>`, `--steps <50..10000>` (default `1000`), `--resolution <768|1024>` (default `1024`), `--learning-rate <float>` (default `0.0005`).

#### Option A — Train Round 2 RIGHT NOW (After Riff Studio Dedupe)

Because the existing Night Factory winners in `LoRAs/round2/` are `512×512`, pass `--resolution 768` if training before regenerating at `1024×1024` (or `--resolution 1024` once you swap in `1024×1024` 4070S/Riff winners):

```bash
# [MAC] Set FAL_KEY once (or source .env)
export FAL_KEY="your-fal-key-here"

# Round 2 — World / Architecture (landscape)
python3 Kolmogorov-LoRA/train.py landscape \
  --zip LoRAs/round2/kolmogorov-landscape-round2.zip \
  --tag round2 --steps 1200 --resolution 768 --learning-rate 0.0005

# Round 2 — Vehicles (vehicle)
python3 Kolmogorov-LoRA/train.py vehicle \
  --zip LoRAs/round2/kolmogorov-vehicle-round2.zip \
  --tag round2 --steps 1200 --resolution 768 --learning-rate 0.0005

# Round 2 — People (person)
python3 Kolmogorov-LoRA/train.py person \
  --zip LoRAs/round2/kolmogorov-person-round2.zip \
  --tag round2 --steps 1200 --resolution 768 --learning-rate 0.0005
```

#### Option B — Train Round 3 Full `1024×1024` Mastery (After 4070S CUDA + Riff Studio Gap-Fill Packs)

Package your `100%` `1024×1024` deduplicated Round-3 zips (`LoRAs/round3/kolmogorov-{landscape,vehicle,person}-round3.zip` — Round-1 `1024px` anchors + 4070S `1024px` CUDA hits + Riff Studio `1024px` gap-fills, ~100–160 crisp pairs per deck):

```bash
# [MAC] Round 3 — Full native 1024x1024 mastery training
export FAL_KEY="your-fal-key-here"

python3 Kolmogorov-LoRA/train.py landscape \
  --zip LoRAs/round3/kolmogorov-landscape-round3.zip \
  --tag round3 --steps 1500 --resolution 1024 --learning-rate 0.0004

python3 Kolmogorov-LoRA/train.py vehicle \
  --zip LoRAs/round3/kolmogorov-vehicle-round3.zip \
  --tag round3 --steps 1400 --resolution 1024 --learning-rate 0.0004

python3 Kolmogorov-LoRA/train.py person \
  --zip LoRAs/round3/kolmogorov-person-round3.zip \
  --tag round3 --steps 1400 --resolution 1024 --learning-rate 0.0004
```

**Immediately flip every new Round-2 / Round-3 `.safetensors` after download** so ComfyUI, `kolmogorov_blitz.py`, and Mac Draw Things can use it:

```bash
# [MAC or WIN 4070S] Inspect and flip any newly downloaded Round-2/3 safetensors
python3 tools/flip_krea2_lora.py path/to/new_lora.safetensors -t comfyui -o Kolmogorov-LoRA/local/loras/kolmogorov_architecture_r3_comfyui.safetensors
python3 tools/flip_krea2_lora.py path/to/new_lora.safetensors -t diffusers -o Kolmogorov-LoRA/local/loras/kolmogorov_architecture_r3_diffusers.safetensors
python3 tools/flip_krea2_lora.py path/to/new_lora.safetensors -t drawthings -o Kolmogorov-LoRA/local/models/kolmogorov_architecture_r3.ckpt
```

### Step 2.7 — Copy-Paste Batch Prompt Packs to Add (`tools/build_night_manifest.py` / `tools/night_factory_manifest.json` & `tools/blitz_manifest.json`)

Save the JSON below as `tools/blitz_round3_gaps.json` (ready to run immediately via `tools/kolmogorov_blitz.py --backend cuda --cpu-offload --manifest tools/blitz_round3_gaps.json --out renders/kolmogorov_blitz_r3 --max-minutes 0`) **and/or** append the `(id, prompt)` tuples straight into `PLACES`, `VEHICLES`, and `PEOPLE` in `tools/build_night_manifest.py` then re-run `python3 tools/build_night_manifest.py` to regenerate `tools/night_factory_manifest.json`.

Every prompt below uses clean Kolmo style naming (zero console brand names, zero fog) and explicit enterable/openable geometry cues:

```json
{
  "defaults": {
    "steps": 8,
    "cfg": 1.0,
    "lora_scale": 0.95,
    "width": 1024,
    "height": 1024,
    "seeds_per_item": 2,
    "base_seed": 73000,
    "style_tail": "Low-poly real-time 3D game screenshot with blunt faceted geometry, dense chunky point-sampled pixel textures on every surface, hard aliased edges and bright clear light, zero fog."
  },
  "jobs": [
    { "id": "r3_wld_rambler_exterior_suburb", "deck": "world", "prompt": "A 1960s single-story suburban rambler ranch house with pale sage lap siding, brick planter box, carport, concrete driveway, and real recessed openable front doorway showing interior hallway depth inside, clear daylight." },
    { "id": "r3_wld_rambler_backyard_shed", "deck": "world", "prompt": "Backyard of a mid-century suburban rambler house with weathered chain-link fence, wooden deck steps, aluminum lawn chairs, and an openable corrugated garden shed showing lawnmower and shelves inside." },
    { "id": "r3_wld_basement_woodpanel_recroom", "deck": "world", "prompt": "Inside a 1970s suburban house wood-paneled basement rec room with low drop-ceiling tiles, plaid sectional sofa, chunky CRT television on a rolling cart, pool table, concrete staircase rising to a door, and warm ceiling lamps." },
    { "id": "r3_wld_basement_workshop_utility", "deck": "world", "prompt": "Inside a painted cinderblock residential basement utility workshop with water heater, copper pipes, pegboard wall of hand tools, plywood workbench with bench vise, metal shelving, and concrete floor." },
    { "id": "r3_wld_room_living_furnished", "deck": "world", "prompt": "First-person walk-in interior view of a lived-in suburban living room with patterned rug, chunky corduroy couch, wooden coffee table with mugs and magazines, bookshelf, floor lamp, and open doorway into a kitchen." },
    { "id": "r3_wld_room_kitchen_retro", "deck": "world", "prompt": "First-person walk-in interior view of a compact 1980s residential kitchen with linoleum checkerboard floor, laminate countertops, boxy refrigerator, four-burner stove, hanging dish towel, dinette table, and sunny window." },
    { "id": "r3_wld_room_bedroom_cluttered", "deck": "world", "prompt": "First-person interior view of a teenager's low-poly bedroom with rumpled patchwork quilt bed, wooden desk holding a beige CRT desktop PC, wall posters, milk-crate record shelf, and propped electric guitar." },
    { "id": "r3_wld_room_bathroom_tiled", "deck": "world", "prompt": "Walk-in interior view of a vintage mint-green tiled residential bathroom with porcelain pedestal sink, mirrored medicine cabinet slightly ajar, cast-iron tub with shower curtain, and radiator." },
    { "id": "r3_wld_int_bodega_aisles", "deck": "world", "prompt": "First-person view inside a cramped urban corner bodega grocery with tall metal gondola shelves packed with chunky cereal boxes and cans, humming glass-door beverage coolers, deli counter, and checkered floor tiles." },
    { "id": "r3_wld_int_mechanic_garage", "deck": "world", "prompt": "Inside an independent two-bay auto mechanic garage with a boxy sedan raised on a red hydraulic two-post lift, rolling red steel tool chests, tire balancer, oil drums, hanging shop lights, and wide-open roll-up bay door." },
    { "id": "r3_wld_int_diner_booths", "deck": "world", "prompt": "Inside a retro roadside diner looking down a chrome-trimmed Formica counter with spinning red vinyl stools, sunlit teal vinyl booths, pie display dome, coffee carafes, and kitchen pass-through window." },
    { "id": "r3_wld_int_laundromat_night", "deck": "world", "prompt": "Inside a fluorescent-lit 24-hour neighborhood laundromat with rows of stainless front-loading washing machines, quarter change machine, plastic laundry baskets on a folding table, and street outside the glass front." },
    { "id": "r3_wld_monument_hero_statue", "deck": "world", "prompt": "A weathered verdigris bronze equestrian civic statue atop a tiered granite plinth surrounded by octagonal stone plaza paving, iron bollards, and low-poly park benches in crisp afternoon daylight." },
    { "id": "r3_wld_monument_civic_fountain", "deck": "world", "prompt": "A chunky tiered concrete and brass civic plaza fountain with stepped octagonal basin, blocky turquoise water jets, carved stone plinths, and surrounding modular brick colonnade buildings." },
    { "id": "r3_wld_monument_brutalist_obelisk", "deck": "world", "prompt": "A bold geometric concrete and teal-enamel municipal memorial obelisk with relief plaques, stepped amphitheater seating, and flagpoles in a sunlit downtown civic square." },
    { "id": "r3_wld_wildlife_stray_dog_alley", "deck": "world", "prompt": "A blocky low-poly scruffy brown stray mutt dog standing beside a dented metal trash can and brick alley steps in bright daylight, faceted canine geometry with crisp point-sampled fur pixels." },
    { "id": "r3_wld_wildlife_pigeons_plaza", "deck": "world", "prompt": "A small flock of chunky faceted low-poly city pigeons pecking crumbs around a cast-iron park bench and cobblestone plaza curb, crisp readable low-poly bird silhouettes." },
    { "id": "r3_wld_wildlife_forest_deer", "deck": "world", "prompt": "Two faceted low-poly whitetail deer standing beside a gravel rural road, wooden rail fence, and pine trees in clear morning daylight, crisp point-sampled coat texture." },
    { "id": "r3_wld_wildlife_alley_cat_bodega", "deck": "world", "prompt": "A chunky orange tabby low-poly bodega cat perched atop stacked plastic milk crates outside a brick corner shop doorway, faceted geometry and dense pixel fur texture." },
    { "id": "r3_wld_clutter_plushies_shelf", "deck": "world", "prompt": "Close-up game view of a wooden bedroom shelf packed with chunky faceted low-poly plush toys, a stitched bear, a teal frog plushie, stack of VHS tapes, and a plastic alarm clock." },
    { "id": "r3_wld_clutter_music_bandroom", "deck": "world", "prompt": "Corner of a garage band practice room packed with a faceted sunburst electric guitar on a stand, boxy tube amplifier stack, compact 4-piece drum kit, chunky analog synthesizer on an X-stand, and coiled cables." },
    { "id": "r3_wld_clutter_desk_electronics", "deck": "world", "prompt": "Close-up of a cluttered plywood workshop desk holding a chunky beige CRT monitor, retro grey cartridge game console with wired controllers, soldering iron, coffee mug, and cardboard hardware parts bins." },
    { "id": "r3_wld_road_cobblestone_alley", "deck": "world", "prompt": "Eye-level perspective down a curving European-style worn granite cobblestone city street with raised stone curbs, iron streetlamps, parked compact hatchback, and real recessed shop doorways along brick facades." },
    { "id": "r3_wld_road_cobblestone_plaza_birdseye", "deck": "world", "prompt": "High bird's-eye isometric view of an octagonal granite cobblestone civic intersection with tram tracks, crosswalk blocks, fountain centerpiece, market stalls, and parked delivery vans." },
    { "id": "r3_wld_shinobi_rooftop_catwalk", "deck": "world", "prompt": "Dramatic rooftop traversal view across stepped terracotta-tiled timber eaves, steel fire-escape catwalks, rooftop water towers, and glowing vertical alley signage overlooking a dense night city block." },
    { "id": "r3_tex_cobblestone_ortho", "deck": "world", "width": 512, "height": 512, "prompt": "A seamless tileable orthographic material texture sheet of worn grey-brown granite cobblestones set in dark sandy mortar with subtle moss specks, flat uniform top-down lighting, no perspective, no border, no shadows." },
    { "id": "r3_tex_wood_paneling_basement", "deck": "world", "width": 512, "height": 512, "prompt": "A seamless tileable orthographic material texture sheet of 1970s grooved warm walnut basement wood wall paneling with subtle grain variation, flat uniform lighting, no perspective, no border, no shadows." },
    { "id": "r3_tex_diner_checkered_tile", "deck": "world", "width": 512, "height": 512, "prompt": "A seamless tileable orthographic material texture sheet of scuffed black-and-cream checkerboard ceramic diner floor tiles with gritty grout lines, flat uniform top-down lighting, no perspective, no border, no shadows." },
    { "id": "r3_tex_cinderblock_painted", "deck": "world", "width": 512, "height": 512, "prompt": "A seamless tileable orthographic material texture sheet of pale grey painted concrete cinderblock basement masonry with subtle mortar joints and wear, flat uniform lighting, no perspective, no border, no shadows." },
    { "id": "r3_car_interior_cockpit_pov", "deck": "cars", "prompt": "First-person driver-seat view inside a boxy 1988 beater sedan looking over a chunky faceted steering wheel, glowing analog speedometer cluster, taped dashboard, floor gear shifter, and cracked windshield showing a desert highway." },
    { "id": "r3_car_open_doors_3q", "deck": "cars", "prompt": "A boxy 1986 hatchback car parked on flat concrete with BOTH front doors swung wide open revealing plaid bucket seats, steering wheel, center console shifter, and interior door panels, three-quarter front view." },
    { "id": "r3_car_popped_hood_engine_bay", "deck": "cars", "prompt": "Three-quarter front close-up of a rusty square-body pickup truck with its metal hood propped wide open on a prop rod exposing a chunky low-poly V8 engine block, orange air cleaner, battery, radiator, and hoses." },
    { "id": "r3_car_open_trunk_cargo", "deck": "cars", "prompt": "Three-quarter rear view of a dented beige 1989 sedan with its trunk lid propped wide open revealing a spare wheel, red metal toolbox, jerry can, and cardboard box resting on worn trunk carpet." },
    { "id": "r3_car_van_open_rear_cargo", "deck": "cars", "prompt": "Three-quarter rear view of a weathered white cargo panel van with both rear barn doors swung wide open showing plywood-lined cargo interior, stacked plastic crates, tool shelves, and wheel-well humps." },
    { "id": "r3_car_longdrive_mismatched_beater", "deck": "cars", "prompt": "A sun-baked boxy 1982 Eastern-European compact sedan with faded teal body, one rusted orange replacement driver door, mismatched steel wheels, and a welded roof rack loaded with a spare tire and jerry cans on desert dirt." },
    { "id": "r3_car_harbor_tugboat", "deck": "cars", "prompt": "A chunky low-poly red-and-black harbor utility tugboat with rubber tire fenders, squared wheelhouse cabin with open doorway, funnel stack, and coiled tow ropes docked on calm faceted water." },
    { "id": "r3_car_subway_railcar", "deck": "cars", "prompt": "A corrugated brushed-steel 1980s city commuter subway railcar with sliding double doors standing open revealing orange fiberglass bench seats and grab poles inside, three-quarter view on rails." },
    { "id": "r3_ppl_shinobi_runner_apose", "deck": "people", "prompt": "An agile urban shinobi rooftop runner in dark indigo wrapped tunic, red cloth scarf, taped shin guards, and split-toe boots standing in a clean rigging A-pose with straight arms 45 degrees out, full body on neutral grey." },
    { "id": "r3_ppl_shinobi_crouch_roof", "deck": "people", "prompt": "An agile masked rooftop runner crouched low on corrugated metal roof panels with flowing red scarf and short blade strapped across the back, dynamic three-quarter action silhouette." },
    { "id": "r3_ppl_seated_driver_cab", "deck": "people", "prompt": "A weathered jacketed driver seated behind the steering wheel inside an open-door boxy sedan cab gripping the wheel and gearstick, visible through the open door frame, full three-quarter view." },
    { "id": "r3_ppl_mechanic_under_hood", "deck": "people", "prompt": "A woman mechanic in grease-stained blue coveralls leaning forward with a wrench into the propped-open engine bay of a dusty 1980s sedan inside a garage, natural full-body three-quarter action view." },
    { "id": "r3_ppl_turnaround_back_tpose", "deck": "people", "prompt": "Clean orthographic BACK view of a city courier in an orange utility jacket, canvas backpack, and olive cargo pants standing in a symmetrical T-pose with arms straight horizontally on plain neutral grey backdrop, full body head to toe." },
    { "id": "r3_ppl_turnaround_side_tpose", "deck": "people", "prompt": "Clean orthographic SIDE profile view of a garage mechanic woman in blue coveralls and tool belt standing straight with neutral arms at sides on plain neutral grey backdrop, full body head to toe." }
  ]
}
```

---

## Section 3 — 24/7 Local 3D Factory on the 4070 Super (`cubicwave-sand3d-7b-v4`)

### 3.1 Model & VRAM Facts (Verified in `tools/hf_train_sand3d_7b_v4.py` & `LoRAs/sand3d_mlx/data_v4/receipt.json`)

- **Base Model:** `Qwen/Qwen2.5-Coder-7B-Instruct`
- **2-Stage Training:** LoRA `r=32`, `alpha=64`, `target_modules="all-linear"`:
  - **Stage 1:** `8,000` AST-verified Sandflow `sand3d` programs (`articraft`, `simready`, `objaverse`, `automate`) — API grammar lock-in.
  - **Stage 2:** `840` CubicWave C12 + work-order + `138` synthetic compiler-traceback repair rows (built from `299` unique CubicWave programs; `51` valid / `30` test held out by piece ID).
- **HF Repo:** `pifreak/sand3d-c12-qwen2.5-coder-7b-v4-GGUF` (private repo)
- **Quantization:** `cubicwave-sand3d-7b-v4-q8_0.gguf` (~**8.1 GB**) + bundled `Modelfile` (Qwen 2.5 ChatML multi-turn `TEMPLATE`, `<|im_start|>`/`<|im_end|>`/`<|endoftext|>` stop tokens, `temperature 0.2`, `top_p 0.9`, `repeat_penalty 1.0`, `num_ctx 8192`, `SYSTEM` matching `LORA_SFT_SYSTEM`).
- **4070 Super VRAM Fit:** `8.1 GB` weights + `~1.4 GB` Q8_0 KV cache at `8192` ctx (`OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0`) = **~9.5–10.3 GB / 12.0 GB VRAM** → **100% GPU-resident, zero CPU spill, ~70–95 tok/s**.

### 3.2 Exact Windows 11 PowerShell Pull & Ollama Registration

```powershell
# [WIN 4070S] 1. Ensure HF CLI is installed & authenticated (repo is private!)
uv tool install huggingface_hub
hf auth login

# [WIN 4070S] 2. Download Q8_0 GGUF (~8.1 GB) + Modelfile
hf download pifreak/sand3d-c12-qwen2.5-coder-7b-v4-GGUF --local-dir C:\AI\cubicwave-sand3d-7b-v4

# [WIN 4070S] 3. Inspect the bundled Modelfile before creating
Get-Content C:\AI\cubicwave-sand3d-7b-v4\Modelfile

# [WIN 4070S] 4. Register in Ollama
Set-Location C:\AI\cubicwave-sand3d-7b-v4
ollama create cubicwave-sand3d -f Modelfile

# [WIN 4070S] 5. Confirm model registered & ensure 12 GB VRAM env vars are set (setup-worker.ps1 sets FA+KV; set here too if skipped, then restart Ollama)
ollama list
[Environment]::SetEnvironmentVariable("OLLAMA_FLASH_ATTENTION", "1", "User")
[Environment]::SetEnvironmentVariable("OLLAMA_KV_CACHE_TYPE", "q8_0", "User")
[Environment]::SetEnvironmentVariable("OLLAMA_KEEP_ALIVE", "60m", "User")
```

Verify 100% GPU residency (`100% GPU` in `PROCESSOR` column) after one warm-up call:

```powershell
# [WIN 4070S] Quick local warm-up + GPU residency check
ollama run cubicwave-sand3d "Piece ID: test_crate`nBrief: Simple 600x600x600 mm pine wood shipping crate seated at z=0.`nWrite the complete sand3d Python module defining def build():."
ollama ps
nvidia-smi --query-gpu=name,memory.used,memory.total,utilization.gpu --format=csv
```

### 3.3 Verify LAN `:11434/v1` from Mac + Single-Piece Proof

> **Architecture Note (Mac Orchestrator + Windows 4070S GPU):** `tools/kolmogorov_mini3d.py` invokes `SAND3D_PY = .venv-sand3d/bin/python` and `node ./node_modules/gltf-validator` locally for Blender compilation, anti-wafer/connected-solid/hollow-building gates, and Khronos validation. Running `tools/kolmogorov_mini3d.py` **on the Mac** with `--api-base http://<WIN_IP>:11434/v1` offloads 100% of LLM inference to the RTX 4070 Super over LAN while using the Mac's already-verified `.venv-sand3d` + `gltf-validator` with zero Windows path tweaks!

```bash
# [MAC] 1. Verify LAN endpoint sees cubicwave-sand3d
export WIN_IP="192.168.1.XXX"   # replace with your Windows LAN IP from setup-worker.ps1
curl -s "http://${WIN_IP}:11434/v1/models" | python3 -m json.tool

# [MAC] 2. Real timed smoke completion over LAN
curl -s -w "\nHTTP %{http_code} | total %{time_total}s\n" \
  "http://${WIN_IP}:11434/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ollama" \
  -d '{
    "model": "cubicwave-sand3d",
    "temperature": 0.2,
    "max_tokens": 256,
    "messages": [
      {"role": "user", "content": "Piece ID: smoke_bollard\nBrief: Cast iron harbor bollard, 260x260x520 mm, seated at z=0.\nWrite the complete sand3d Python module defining def build():."}
    ]
  }' | head -c 800

# [MAC] 3. End-to-end compiler + Khronos validation proof via tools/kolmogorov_mini3d.py
.venv-mini3d/bin/python tools/kolmogorov_mini3d.py generate \
  --api-base "http://${WIN_IP}:11434/v1" \
  --model cubicwave-sand3d \
  --sft-system \
  --shots 0 \
  --retries 3 \
  --temp 0.2 \
  --rep-penalty 1.0 \
  --id smoke_iron_bollard \
  --dims 260,260,520 \
  --prompt "Chunky dark steel harbor bollard seated at z=0: 260x260x40 base plate, 140mm octagonal post h=420, 200mm domed cap h=60."
```

**Why Every Flag Is Locked In (Verified in `tools/kolmogorov_mini3d.py`):**
- `--api-base http://<WIN_IP>:11434/v1` — routes OpenAI chat completions to the 4070 Super Ollama LAN server.
- `--model cubicwave-sand3d` — our `Q8_0` `v4` fine-tune.
- `--sft-system` — sends exact `LORA_SFT_SYSTEM` string the model trained on.
- `--shots 0` — zero few-shot bloat (faster TTFT + prevents few-shot primitive-copying).
- `--retries 3` — **1 initial attempt + 3 compiler-feedback repair retries = max 4 attempts total** (escalates temp `0.20 → 0.24 → 0.28 → 0.32` and feeds exact Blender/AABB/wafer/Khronos diagnostics into the next turn, exercising the model's `138` Stage-2 repair examples).
- `--temp 0.2 --rep-penalty 1.0` — deterministic code tokens; never raise `--rep-penalty > 1.0` (mutates Python identifiers).
- Add `--joints <j1,j2>` automatically for articulated pieces (doors, drawers, lids, gates) so `run_compile_check` verifies exact exported `s3d.joint` names.

### 3.4 Copy-Paste 24/7 Batch Driver Over `docs/metropolis-work-orders/master_queue.jsonl`

Drives the entire 1,000+ item `docs/metropolis-work-orders/master_queue.jsonl` queue unattended, **max 4 attempts per item** (`--retries 3`), fully resumable, and **auto-skips + logs every 4-strike failure** (with exact failure stage + Blender/Khronos error strings from `out_sand3d_hf/receipts/<id>.json`) to **`out_sand3d_hf/failed_for_hero_queue.jsonl`** for Gemini / human hero sculpting!

> Set `ONLY_TIER="7b-auto"` to burn all automated pieces first and defer `hero-gemini` landmarks, or `ONLY_TIER="all"` to let `v4` take a swing at everything.

```bash
# [MAC] 24/7 Resumable Metropolis 3D Factory (drives 4070 Super LAN Ollama)
export WIN_IP="192.168.1.XXX"
export ONLY_TIER="7b-auto"      # "7b-auto" or "all"

python3 - <<'PY'
import json, os, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path.cwd()
WIN_IP = os.environ["WIN_IP"]
ONLY_TIER = os.environ.get("ONLY_TIER", "7b-auto")
QUEUE_PATH = ROOT / "docs" / "metropolis-work-orders" / "master_queue.jsonl"
OUT_DIR = ROOT / "out_sand3d_hf"
HERO_LOG = OUT_DIR / "failed_for_hero_queue.jsonl"
PY_BIN = ROOT / ".venv-mini3d" / "bin" / "python"

OUT_DIR.mkdir(parents=True, exist_ok=True)
failed_ids = set()
if HERO_LOG.exists():
    for line in HERO_LOG.read_text().splitlines():
        if line.strip():
            failed_ids.add(json.loads(line)["id"])

items = [json.loads(l) for l in QUEUE_PATH.read_text().splitlines() if l.strip()]
if ONLY_TIER != "all":
    items = [it for it in items if it.get("tier") == ONLY_TIER]

passed = skipped = failed = 0
t_start = time.monotonic()
print(f"[factory] Loaded {len(items)} items (tier={ONLY_TIER}) -> http://{WIN_IP}:11434/v1", flush=True)

for idx, it in enumerate(items, 1):
    pid = it["id"]
    glb = OUT_DIR / f"{pid}.glb"
    if glb.exists() and glb.stat().st_size > 0:
        skipped += 1
        continue
    if pid in failed_ids:
        skipped += 1
        continue

    cmd = [
        str(PY_BIN), "tools/kolmogorov_mini3d.py", "generate",
        "--api-base", f"http://{WIN_IP}:11434/v1",
        "--model", "cubicwave-sand3d",
        "--sft-system",
        "--shots", "0",
        "--retries", "3",
        "--temp", "0.2",
        "--rep-penalty", "1.0",
        "--out-dir", str(OUT_DIR),
        "--id", pid,
        "--prompt", it["prompt"],
    ]
    if it.get("dims_mm"):
        cmd += ["--dims", ",".join(str(x) for x in it["dims_mm"])]
    if it.get("joints"):
        cmd += ["--joints", ",".join(it["joints"])]

    t0 = time.monotonic()
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    dt = round(time.monotonic() - t0, 1)

    if proc.returncode == 0 and glb.exists():
        passed += 1
        rate = passed / max(1, passed + failed) * 100.0
        print(f"[{idx}/{len(items)}] PASS {pid} ({dt}s) | pass={passed} fail={failed} ({rate:.1f}%)", flush=True)
    else:
        failed += 1
        rec_path = OUT_DIR / "receipts" / f"{pid}.json"
        rec = json.loads(rec_path.read_text()) if rec_path.exists() else {}
        chk = rec.get("check") or {}
        entry = {
            "id": pid,
            "category": it.get("category"),
            "tier": it.get("tier"),
            "dims_mm": it.get("dims_mm"),
            "joints": it.get("joints", []),
            "tri_budget": it.get("tri_budget"),
            "prompt": it.get("prompt"),
            "attempts": len(rec.get("attempts") or []),
            "stage": chk.get("stage", "process_error"),
            "problems": chk.get("problems") or [(proc.stderr or proc.stdout)[-400:]],
            "receipt_path": str(rec_path.relative_to(ROOT)) if rec_path.exists() else None,
            "elapsed_sec": dt,
            "logged_at": datetime.now(timezone.utc).isoformat(),
        }
        with HERO_LOG.open("a") as fh:
            fh.write(json.dumps(entry) + "\n")
        failed_ids.add(pid)
        rate = passed / max(1, passed + failed) * 100.0
        print(f"[{idx}/{len(items)}] FAIL->HERO {pid} ({dt}s, {entry['stage']}) | pass={passed} fail={failed} ({rate:.1f}%)", flush=True)

mins = round((time.monotonic() - t_start) / 60.0, 1)
print(f"[factory DONE] elapsed={mins}m | pass={passed} | fail->hero={failed} | skipped={skipped}", flush=True)
PY
```

Inspect what escalated into the Gemini/human hero queue any morning (`[MAC]`):

```bash
# [MAC] Count escalated pieces by failure stage & category
python3 -c "import json, collections, pathlib; p = pathlib.Path('out_sand3d_hf/failed_for_hero_queue.jsonl'); rows = [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.exists() else []; print('Total hero-escalated:', len(rows)); print('By stage:', dict(collections.Counter(r['stage'] for r in rows))); print('By category:', dict(collections.Counter(r['category'] for r in rows)))"
```

---

## Section 4 — Nightly / Weekend 4070S Burn Schedule

### 4.1 Hard 12 GB VRAM Budget & Throughput Math

**Golden Rule:** Run **ONE** GPU workload at a time. Never leave `cubicwave-sand3d` loaded in Ollama while starting Krea-2 CUDA renders (or vice versa), or Windows will spill layers into PCIe system RAM and tank speed 10×.

| Workload | VRAM Footprint | System RAM (64 GB) | Measured / Expected Speed | 8-Hour Overnight Yield | Clean Stop Command |
|---|---:|---:|---|---|---|
| **Ollama `cubicwave-sand3d` (`Q8_0`, `num_ctx 8192`)** | **~9.5–10.3 GB** | ~1–2 GB | **70–95 tok/s** (~10–18 s/attempt + ~3–5 s Blender/Khronos compile = **~28–45 s/piece avg** at 1.6–2.0 attempts) | **~640–1,000 pieces / night** | `ollama stop cubicwave-sand3d` |
| **CUDA `kolmogorov_blitz.py --backend cuda --cpu-offload` (`1024×1024`, 8 steps)** | **~8.5–10.8 GB** | ~14–22 GB (offloaded text encoder + swapped blocks) | **12–22 s/image** (+ ~2 min one-time pipeline load) | **~1,300–2,300 raw `1024px` PNGs / night** | `Ctrl+C` (resumable per-file!) |
| **ComfyUI LAN `:8188` (Krea-2 Turbo FP8/Q6 + Qwen 3 VL offload)** | **~9.0–11.2 GB** | ~12–20 GB | **10–25 s/image** at `1024×1024` | Interactive prompt & texture R&D | Close `start-comfyui-lan.ps1` |
| **`tools/rgb555_dither.py` (CPU, Ryzen 9800X3D)** | **0 GB** | < 0.5 GB | **~0.2–0.5 s/image** | Runs anytime alongside either GPU burn! | — |
| **FAL `Kolmogorov-LoRA/train.py` (`fal-ai/krea-2-trainer`)** | **0 GB local** (cloud) | — | **~15–25 min / LoRA** (can submit all 3 decks concurrently!) | 3 full LoRAs in < 30 min wall-clock | — |

### 4.2 Zero-Waste Weekly / Weekend Execution Checklist

#### Night 0 — Bootstrap & Proofs (45 min active)
- [ ] `[WIN 4070S]` Run Admin PowerShell `.\windows11-nvidia-box\setup-worker.ps1` (pass `-SkipModelPulls` if skipping starter pulls). Record `<WIN_IP>`.
- [ ] `[WIN 4070S]` Verify all 3 paid LoRA `.safetensors` (`234,677,352` B each) + flipped `*_comfyui.safetensors` & `*_diffusers.safetensors` via `python tools/flip_krea2_lora.py --all`.
- [ ] `[WIN 4070S]` Pull `pifreak/sand3d-c12-qwen2.5-coder-7b-v4-GGUF` and run `ollama create cubicwave-sand3d -f Modelfile`. Confirm `100% GPU` in `ollama ps`.
- [ ] `[MAC]` Verify `curl http://<WIN_IP>:11434/v1/models` and pass 1 live proof piece (`smoke_iron_bollard`) through `tools/kolmogorov_mini3d.py generate`.

#### Night 1 — 3D Metropolis Burn #1 (`7b-auto` Wave — 8 hrs AFK)
- [ ] `[WIN 4070S]` Confirm ComfyUI is stopped (`nvidia-smi` shows only Ollama).
- [ ] `[MAC]` Launch the Section 3.4 batch driver over `docs/metropolis-work-orders/master_queue.jsonl` (`ONLY_TIER="7b-auto"`).
- [ ] **Expected morning yield:** **~650–950 Khronos-VALID `.glb`s** in `out_sand3d_hf/` + automatic triage of hard/failing pieces into `out_sand3d_hf/failed_for_hero_queue.jsonl`.

#### Day 1 Evening — Curation & Riff Studio Gap-Fill Sprint (60 min active)
- [ ] `[MAC]` Launch `uv run --with "google-genai>=1.0.0" --with pillow --with fal-client python3 tools/riff_studio.py --port 8795`.
- [ ] `[MAC]` Vote any remaining Arena picks (`python3 tools/arena_server.py --port 8790`), then click **Export Round-2** in **Riff Studio** so `dedupe_arena_pairs=True` strips the `148` twin duplicates.
- [ ] `[MAC]` (Optional fast jump) Launch the 3 Round-2 FAL trainings (`--resolution 768 --tag round2`) while you prep the Round-3 CUDA blitz!
- [ ] `[MAC]` Use Riff Studio (`gemini-nano-banana-2.1` + Round-1 `--sref` anchors) for 20–30 minutes on the hardest novel concepts (wood-paneled basements, popped car engine bays, plushies/instruments, Shinobi runners) to seed instant `1024×1024` Round-3 anchors.

#### Night 2 — 4070 Super Native `1024×1024` Image Blitz (3–5 hrs AFK)
- [ ] `[WIN 4070S]` Run `ollama stop cubicwave-sand3d` (free all 12 GB VRAM!).
- [ ] `[WIN 4070S]` Generate the `21` missing Night Factory vehicles at `1024×1024` (`tools/blitz_nf_missing21.json`, `21 × 2 = 42` imgs = **~10–15 min**).
- [ ] `[WIN 4070S]` Run the full Round-3 gap-fill prompt pack (`tools/blitz_round3_gaps.json` from Section 2.7, `43` prompts × `4` seeds = `172` native `1024×1024` PNGs = **~45–65 min**!).
- [ ] `[WIN 4070S]` Run `tools/blitz_manifest.json` at `--size 1024 --seeds-per-item 4` (`22` prompts × `4` seeds = `88` PNGs = **~25–35 min**).
- [ ] `[WIN 4070S]` Batch-run `tools/rgb555_dither.py` across all new raw renders on the Ryzen 9800X3D (**~2 min**).
- [ ] `[WIN 4070S]` Finish approved orthographic material sheets (`r3_tex_*`) through `tools/kolmogorov_texture.py` into `out/textures/kolmogorov/`.

#### Weekend Day — Round-3 `1024×1024` LoRA Upgrade + 3D Drain & Hero Pass
- [ ] `[MAC]` Curate the ~300 new `1024×1024` 4070S renders + Riff Studio winners → package clean deduplicated `LoRAs/round3/kolmogorov-{landscape,vehicle,person}-round3.zip` (zero `512px` files, zero raw+rgb555 twin dupes!).
- [ ] `[MAC]` Run the 3 Round-3 `Kolmogorov-LoRA/train.py ... --resolution 1024 --tag round3` cloud jobs (~25 min total). Download + run `tools/flip_krea2_lora.py` for ComfyUI, Diffusers, and Draw Things `.ckpt`.
- [ ] `[WIN 4070S]` Stop ComfyUI/blitz, resume Ollama `cubicwave-sand3d`, and let Night 3 drain the remaining items in `docs/metropolis-work-orders/master_queue.jsonl` to **100% completion**.
- [ ] `[MAC]` Sweep `out_sand3d_hf/failed_for_hero_queue.jsonl` + `tier == "hero-gemini"` landmarks with Gemini / human hero sculpting, then roll newly green hero programs straight into `tools/build_v4_dataset.py` for **`v5`**!

```mermaid
flowchart LR
    A["4070S CUDA Blitz + ComfyUI\n(1024x1024, 12-22s/img)"] --> B["RGB555 Bayer Dither\n(Ryzen 9800X3D)"]
    B --> C["Arena :8790 + Riff Studio :8795\n(Deduped 1024px Zips)"]
    C --> D["FAL Krea-2 RAW Train\n(Round 2 -> Round 3)"]
    D --> E["flip_krea2_lora.py --all\n(ComfyUI / Diffusers / .ckpt)"]
    E --> A
    E --> F["kolmogorov_texture.py\n(512 px/m Seamless Atlases)"]

    G["docs/metropolis-work-orders/\nmaster_queue.jsonl (1,000+)"] --> H["Mac kolmogorov_mini3d.py\n(--api-base 4070S :11434/v1)"]
    H -->|"Pass (<=4 attempts)\nKhronos VALID"| I["out_sand3d_hf/*.glb"]
    H -->|"Fail (4 strikes)\nAuto-skip + log"| J["out_sand3d_hf/\nfailed_for_hero_queue.jsonl"]
    J --> K["Gemini / Human Hero Sculpt\n-> Future v5 SFT Corpus"]
```
