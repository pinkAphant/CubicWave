# WO-C12-015 verification receipt

## Delivered geometry

Seven GLBs were built from `sand3d/queue_fragments/WO-C12-015.json` by `delivery/beach-stairs/build_delivery.py`.

| Piece | Sorted world dimensions (mm) | Triangles | Nodes | Colliders |
|---|---:|---:|---:|---:|
| `c12_stone_stair_3x6` | 3000 × 3000 × 6000 | 240 | 20 | 20 separate tread colliders |
| `c12_stone_stair_rail` | 3200 × 4060 × 6080 | 144 | 12 | 12 trimesh |
| `c12_stone_stair_end_pad` | 150 × 1000 × 3000 | 8 | 1 | 1 trimesh |
| `c12_stone_stair_footing` | 600 × 1500 × 1500 | 36 | 1 | 1 |
| `c12_stone_landing_3x3` | 600 × 3000 × 3000 | 36 | 1 | 1 |
| `c12_stone_landing_rail` | 60 × 1060 × 3000 | 60 | 5 | 5 |
| `c12_stone_stair_hill_assembly` | 6200 × 7060 × 10040 | 1856 | 115 | 115 trimesh |

Every export is within its fragment triangle budget. The flight is 3000 mm wide, rises 3000 mm over 6000 mm, and contains exactly 20 separate tread meshes.

## Exact rise/run table

All treads are 3000 mm wide. Authored Y is the run direction; top Z is the walking height of each tread.

| Tread | Y start–end (mm) | Going (mm) | Riser (mm) | Top Z (mm) |
|---:|---:|---:|---:|---:|
| 1 | -3000–-2700 | 300 | 150 | 150 |
| 2 | -2700–-2400 | 300 | 150 | 300 |
| 3 | -2400–-2100 | 300 | 150 | 450 |
| 4 | -2100–-1800 | 300 | 150 | 600 |
| 5 | -1800–-1500 | 300 | 150 | 750 |
| 6 | -1500–-1200 | 300 | 150 | 900 |
| 7 | -1200–-900 | 300 | 150 | 1050 |
| 8 | -900–-600 | 300 | 150 | 1200 |
| 9 | -600–-300 | 300 | 150 | 1350 |
| 10 | -300–0 | 300 | 150 | 1500 |
| 11 | 0–300 | 300 | 150 | 1650 |
| 12 | 300–600 | 300 | 150 | 1800 |
| 13 | 600–900 | 300 | 150 | 1950 |
| 14 | 900–1200 | 300 | 150 | 2100 |
| 15 | 1200–1500 | 300 | 150 | 2250 |
| 16 | 1500–1800 | 300 | 150 | 2400 |
| 17 | 1800–2100 | 300 | 150 | 2550 |
| 18 | 2100–2400 | 300 | 150 | 2700 |
| 19 | 2400–2700 | 300 | 150 | 2850 |
| 20 | 2700–3000 | 300 | 150 | 3000 |

## Switchback traversal, support, and rails

The lower flight starts at Z 0 with yaw 0. The upper flight starts at Z 3000 with yaw 6. Two adjacent mid landings have walking surfaces at 3000 mm, and the top beach landing has its walking surface at 6000 mm. The end pad slopes from 0 mm at the ground end to 150 mm at the first tread, with no ground-end lip.

Support is explicit geometry rather than floating landings: 4 + 4 + 9 = **17** separate 600 mm footing blocks support the two mid landings and top landing. Their stacks reach underside heights 2400, 2400, and 5400 mm; the landing slabs are 600 mm thick. The complete assembly has 115 nodes and 115 colliders.

Paired sloped rail members use trimesh colliders. Their inner faces are at |X| = 1520 mm, outside the 3000 mm clear walking width. The lower rail face is 1000 mm above the pitch line: Z 1000 at Y -3000 and Z 4000 at Y 3000, matching the 1000 mm landing-rail height above the 3000 mm mid walking surface.

`delivery/beach-stairs/source_test.py` verifies every table row, every separate tread mesh, bottom/top/pad/landing datums, rail clearance and height, exact footing sockets, flight poses, support intervals, recipe rise, and JSON-array fragment shape.

## External validation and visual inspection

Khronos glTF-Validator 2.0.0-dev.3.10 reports all seven GLBs as VALID: **7 files, 0 errors, 0 tool failures**. Full output is in `khronos_validation.txt`.

The following 1200 × 900 source renders were generated and visually inspected:

- `switchback.png`: both flights, mid/top landings, guards, and supporting stacks.
- `rail_closeup.png`: paired sloped rails and posts outside the tread surface.
- `footing_closeup.png`: mid landing, upper flight departure, rail height, and explicit support blocks.

## Commands and results

```bash
.venv-sand3d/bin/python delivery/beach-stairs/source_test.py
# Ran 7 tests: OK

.venv-sand3d/bin/python delivery/beach-stairs/build_delivery.py
# 7 focused builds: PASS

.venv-sand3d/bin/python delivery/beach-stairs/render_delivery.py
# 3 renders: PASS

GLTF_DIR="$PWD/delivery/beach-stairs" REPORT_OUT="$PWD/delivery/beach-stairs/khronos_validation.txt" bash tools/validate_external.sh
# ALL FILES VALID: 7 files, 0 errors
```

Machine-readable export measurements are in `build_receipt.json`.

## Coordinator integration gates

- The seven fragment entries are merged into `sand3d/queue.json` and marked `ok: true` only after the central gates passed.
- `sand3d/build_and_check.py --only <7 stair ids>` plus the six igloo ids: **13/13 combined PASS**, exact authored/world dimensions, and **13/13 Khronos VALID**. Combined receipt: `out_sand3d/receipts/igloo_stairs_build.txt`.
- `sand3d/c12_gate.py --only <the same 13 ids>`: **13/13 combined PASS**. Receipt: `out_sand3d/receipts/igloo_stairs_c12.txt`.
- Coordinator reran the focused tests: **7/7 PASS**. Switchback, rail, and footing renders were independently reviewed.

## Remaining integration gates

KHR3 reload/runtime, physics, live interaction, and hill-embedded player traversal remain for the integrated runtime. The central per-piece gate does not claim those proofs.
