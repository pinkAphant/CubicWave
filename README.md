# CubicWave — modular kit

A 3.0 m modular architectural kit, generated directly from procedural Python code and exported as glTF 2.0 binary:
every vertex is placed by `tools/` and `sand3d/` from exact integer millimetres, so the numbers in the manifest match the numbers in the file.

## Kolmogorov local image factory

Architecture, people, vehicles, and Sand3D material studies use the three paid Kolmogorov **Krea 2** LoRAs (trained on Krea 2 RAW via `fal-ai/krea-2-trainer`, inferred locally on Krea 2 Turbo in Draw Things). Round 1 training datasets live in `LoRAs/round1/`, Round 2 curated exports in `LoRAs/round2/`, and setup/commands in `Kolmogorov-LoRA/README.md`. Prompts and generation receipts travel with every approved render and texture.

```bash
python3 tools/kolmogorov_generate.py doctor
python3 tools/kolmogorov_generate.py generate architecture --output renders/kolmogorov/architecture.png
python3 tools/kolmogorov_generate.py generate texture_sandstone --output renders/kolmogorov/texture_sandstone.png
python3 tools/kolmogorov_texture.py renders/kolmogorov/texture_sandstone.png out/textures/kolmogorov/sandstone.png --receipt renders/kolmogorov/receipts/texture_sandstone.json
```

## Current verified state

Fresh local checks on 2026-12-01 confirm that the core asset and runtime paths are real and operational:

- `python3 tools/verify_kit.py`: **14/14** original GLBs match their manifests.
- The elevator, escalator, and automatic hotel entrance rebuild with exact dimensions and Khronos `VALID` results; their C12 gates pass.
- `../threejs-khr-world`: TypeScript, production build, and runtime tests pass.
- All **5/5 browser tests** pass, including real Ecctrl + luggage elevator and escalator rides, drawbridge controls, and the vehicle schedule test.
- `delivery/vertical-city/verification-report.json` is a fresh `overall: "passed"` receipt for three stable city reloads, both elevators, both escalators, six curtain packs, and all 13 traversal routes.

The vertical-city recipe reuses **54 unique GLBs across 625 instances**. Its receipt proves the shipped geometry, exact recipe reload, Three/Rapier mechanism behavior, browser controls, dynamic-capsule traversal, and bounded resource lifecycle. It does not claim a finished production game, GPU-upload profiling, or a drivable-car hotel-arrival sequence.

The historical urban implementation receipt is in `docs/c12-urban-expansion-work-orders.md`. Use fresh command output and receipt timestamps for current status; older counts elsewhere in this README describe earlier stages.

## Run the live world

```bash
cd ../threejs-khr-world
npm run dev -- --host 127.0.0.1
```

Open the shown local URL, then choose **URBAN · KHR** for the live mechanisms scene. The standalone route is `/urban-mechanisms.html`.

Verification commands:

```bash
npm test
npm run lint
npm run build
./node_modules/.bin/tsx scripts/verticalCityVerify.ts
npx playwright install chromium  # once, if the test browser is absent
npm run test:browser
```

The browser suite needs CubicWave and `threejs-khr-world` side by side because Vite reads this repository's `out_sand3d/` assets.

## Hugging Face 106k `sand3d` Dataset CLI (`sand3d/hf_fetch.py`)

Search and compile any object from Sandflow's 106,094-program dataset (`cad`, `objaverse`, `articraft`, `simready`, `automate`) straight to a Khronos-VALID KHR `.glb`:

    .venv-sand3d/bin/python sand3d/hf_fetch.py search chair --dataset simready --limit 5
    .venv-sand3d/bin/python sand3d/hf_fetch.py compile simready simready-chair_office_amf_black_a01 --out out_sand3d_hf/hf_smoke.glb

## The sand3d family (out_sand3d/)

Every piece is a Python program in sand3d/programs/ (Sandflow's sand3d, Apache-2.0, over
bpy 5.2 — see docs/sand3d-research.md). Build + check:
`.venv-sand3d/bin/python sand3d/build_and_check.py [--only id1,id2]` — authored dims exact to
the mm, WORLD dims in metres re-proven from the shipped bytes, floors at 0, scale-free nodes,
clean names, per-member doorframe colliders, joints exported by name, KHR_interactivity
toggles, KHR_implicit_shapes + KHR_physics_rigid_bodies physics, and the official Khronos
validator over the directory. `--only` is the swarm's race-free single-piece gate; the
worker contract lives in sand3d/queue.json (dims + joint names + ok per piece).
Previews: `.venv-sand3d/bin/python sand3d/render_previews.py [module ...]` → preview/s3d_*.png.
The urban batch's recorded full-build total is in `docs/c12-urban-expansion-work-orders.md`; do not treat it as a substitute for rerunning the current gate.

House rules learned the hard way (kept here so they stay front-of-mind):

- `at(z=…)` places the part's BASE at z; `at(x=…)` places the FRAME ORIGIN x.
- `join()` rebases the frame to the first member's center — after a join, place with
  `at(…, anchor="-X-Z")` named face anchors.
- Assign materials directly on each primitive part at creation.

The sand3d family (21 pieces): paper/solid/cobble/ashlar walls; single/double frames;
hinged single/double doors; portcullis; stepped-arch gate; casement window (revolute),
sash window (prismatic), barred window, fixed display window; wood/stone/metal skirts;
battlement wall + corner tower (arrow loops via `cut`/`shell` — the kit's first booleans);
Vice City deco facade + GTA III shopfront.

Resume with:

    python3 tools/build_kit.py && python3 tools/build_doors.py && python3 tools/verify_kit.py
    bash tools/validate_external.sh

## Build

    python3 tools/build_kit.py     # 1 s, pure Python + Pillow
    python3 tools/verify_kit.py    # structural + dimensional check, exit 0 = pass

Output lands in `out/`, previews in `preview/`, inventory in `ASSETS.md`.

## Files

| path | what it is |
| --- | --- |
| `tools/anim.py` | moving parts: STEP animations, exact quarter-turn quaternions, KHR tags, select-toggle interactivity graphs |
| `tools/doors_extra.py` | door-family geometries (pivot-authored leaves, portcullis, stepped arch) + self-test |
| `tools/build_doors.py` | the moving door set: 5 tagged, animated .glb files |
| `tools/validate_external.sh` | official Khronos glTF-Validator over every out/*.glb |
| `tools/kitlib.py` | glTF 2.0 writer, box/triangle geometry, graph-paper texture, flat-shaded previewer |
| `tools/build_kit.py` | the kit itself: every dimension in one place |
| `tools/verify_kit.py` | parses the shipped bytes back and compares against the manifest |
| `prompts/asset-kit.md` | the build prompt: method, coordinates, standards, acceptance checks |
| `out/` | generated `.glb` files, texture, manifest |
| `preview/` | renders produced from the shipped geometry |

## Discrete Lattice Placement (`Z³ ⋊ C4`)

Placement is `Z³ ⋊ C4` — integer millimetre translation crossed with discrete quarter turns about Y.
Composition is exact integer arithmetic, so a wall ring closes on the lattice by construction
with exact integer closure. Off-axis angles live directly in the mesh vertices, keeping node transforms clean.

## Verification

`tools/verify_kit.py` reads the `.glb` bytes back and checks the GLB header, chunk lengths,
accessor bounds, that declared `POSITION` min/max match the actual vertex data, that every node
uses identity rest rotation and implicit unit scale, that each bounding box equals the manifest to 1e-6 m, and that the
triangle count matches. It exits 0 when every check passes.
