# CubicWave — modular kit

A 3.0 m modular architectural kit, generated directly from procedural Python code and exported as glTF 2.0 binary:
every vertex is placed by `tools/` and `sand3d/` from exact integer millimetres, so the numbers in the manifest match the numbers in the file.

## Current State (Updated 2026-12-13)

- **100% Local Asset Factory (`RTX 4070 Super 12 GB + 64 GB RAM`, Windows 11 `D:\CubicWave`):**
  - Active flagship weights: `pifreak/sand3d-khr-qwen4-35b-a3b-v6-GGUF` (`Qwen/Qwen4-35B-A3B` **SFT-only**; 25-step GRPO was benchmarked and discarded at `p = 0.87`), served locally via `llama-server.exe` on `http://127.0.0.1:8080` (`$0` API spend).
  - Studio UI (`tools/sand3d_app.py`): `http://127.0.0.1:3141` — see [docs/SAND3D_LOCAL.md](docs/SAND3D_LOCAL.md).
  - **Kimi Vivace / Kimi Code is retired** — all wishlist generation and compiler-diagnostic repairs run 100% locally (`tools/run_wishlist.py`, `tools/retry_wishlist.py`, `HANDOFF.md`).
  - **V7 Clean-Up & Strict Zero-Z-Fight Pipeline:** `tools/apply_v7_clean_patch.py` enforces strict `zfight` rejection + `BVHTree` connectivity + `--max-box-error 0.05` + paired studio/batch prompt formatting — see [HANDOFF.md](HANDOFF.md).
  - **Downstream Engine Target:** `@pinkaphant/kolmo` + `@pinkaphant/ecctrl@beta` + `@khr3/c12` (Y2K HD crisp-faceted C12 cyclotomic snap metropolis).

### Historical Core Kit Receipt (2026-12-01)

Local checks on 2026-12-01 confirmed the core asset and legacy viewer paths:

- `python3 tools/verify_kit.py`: **14/14** original GLBs match their manifests.
- The elevator, escalator, and automatic hotel entrance rebuild with exact dimensions and Khronos `VALID` results; their C12 gates pass.
- Legacy `../threejs-khr-world`: TypeScript, production build, runtime tests, and **5/5 browser tests** passed, including Ecctrl + luggage elevator/escalator rides, drawbridge controls, and vehicle schedule tests.
- `delivery/vertical-city/verification-report.json`: `overall: "passed"` receipt (**54 unique GLBs across 625 instances**, three city reloads, elevators, escalators, six curtain packs, 13 traversal routes).

Historical urban work-order notes are in `docs/c12-urban-expansion-work-orders.md`. Always rely on fresh command output and `HANDOFF.md` / `AGENTS.md` for active workflow state.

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
