# CubicWave — Agent Quickstart (Low-Token Contract)

## Ground Truth
- **Procedural 3D (`sand3d/`):** Python programs in `sand3d/programs/<id>.py` registered in `sand3d/queue.json`, compiled to Khronos-VALID `.glb` in `out_sand3d/`.
- **Single-piece build + validation gate (ALWAYS run after each piece):**
  ```bash
  .venv-sand3d/bin/python sand3d/build_and_check.py --only <id>
  ```
- **Preview render (optional):**
  ```bash
  .venv-sand3d/bin/python sand3d/render_previews.py <id>
  ```
- **Local Image / Texture Factory (`Kolmogorov-LoRA/`):**
  - Trained on **Krea 2 RAW** (`fal-ai/krea-2-trainer`), inferred locally in Draw Things on **Krea 2 Turbo** (`krea_2_turbo_q6p.ckpt`, 8 steps, CFG 1, LoRA weight 0.85).
  - Datasets: `LoRAs/round1/{car,person,world}/` and `LoRAs/round2/`.
  - Single image: `python3 tools/kolmogorov_generate.py generate <architecture|person|vehicle> --prompt "..." --output renders/kolmogorov/<name>.png`
  - AFK batch + RGB555 dither: `python3 tools/kolmogorov_night_factory.py --out /Users/nate/Documents/GitHub/CubicWave/renders/night_factory --backend local --size 512`
  - Vote & export Round-2 `.zip`s (Arena Voter): `python3 tools/arena_server.py --port 8790` (`http://127.0.0.1:8790`)
  - 4-grid Nano Banana 2 riffing + Round-2 builder (Riff Studio): `uv run --with "google-genai>=1.0.0" --with pillow --with fal-client python3 tools/riff_studio.py --port 8795` (`http://127.0.0.1:8795`)
  - Train Round-2 LoRA: `FAL_KEY=... python3 Kolmogorov-LoRA/train.py <landscape|person|vehicle> --zip LoRAs/round2/<deck>.zip --tag round2`

## `sand3d` House Rules (Do Not Violate)
1. `at(z=...)` places the part's **base** at `z`; `at(x=...)` places the **frame origin** `x`.
2. `join()` rebases the frame to the first member's center and drops later members' materials — use `s3d.group()` to keep per-part colors, and after `join()` place using named face anchors like `at(..., anchor="-X-Z")`.
3. Assign materials directly on each primitive part at creation.
4. API gotchas: `s3d.hole()` takes a diameter (not a profile); `cylinder(name, d, h)`; `wedge()` already rises along `+Z` (no `rx` rotation needed); after `ry=90` a `rect(w, h)` loft section maps `w` vertically, so swap `(w, h)`.
5. Floor at `z = 0`, exact integer millimetres, scale-free nodes, clean names, stay under `tri_budget`. Avoid coplanar z-fighting: stop vertical legs cleanly underneath horizontal beams (never overlap at the same plane) and offset stacked deck slabs by at least 10 mm.
6. Copy an existing small program in `sand3d/programs/` and its matching entry in `sand3d/queue.json` as your template rather than inventing fields.

## Execution Discipline
- Work **one piece at a time**: register in `sand3d/queue.json` → write `sand3d/programs/<id>.py` → run `build_and_check.py --only <id>` → verify green before starting the next piece.
- Never claim a piece passed without running `build_and_check.py --only <id>` and seeing it exit `0`.
- Leave a short status note in your final message listing which `<id>`s passed and which (if any) remain so the next agent can resume immediately.
