# WO-C12-013 verification receipt

## Delivered geometry

Six GLBs were built from `sand3d/queue_fragments/WO-C12-013.json` by `delivery/igloo/build_delivery.py`.

| Piece | Sorted world dimensions (mm) | Triangles | Nodes | Colliders | Joints / animations |
|---|---:|---:|---:|---:|---:|
| `c12_igloo_shell_9m` | 5700 × 10000 × 10000 | 2834 | 145 | 145 trimesh | 0 / 0 |
| `c12_igloo_tunnel` | 1700 × 2400 × 2500 | 36 | 3 | 3 | 0 / 0 |
| `c12_igloo_door` | 202.5 × 2000 × 2300 | 176 | 4 | 4 | 1 / 2 |
| `c12_igloo_furniture` | 1500 × 2500 × 5700 | 96 | 8 | 8 | 0 / 0 |
| `c12_igloo_storage_dome` | 2650 × 5000 × 5000 | 1272 | 73 | 73 trimesh | 0 / 0 |
| `c12_igloo_9m` | 5700 × 10000 × 10882.755 | 3142 | 160 | 160 trimesh | 1 / 2 |

Every export is within its fragment triangle budget. The door joint is `inner_door_hinge`, range 0–95°.

## Twelve-course shell and exact seams

All plan rings have twelve vertices at exact 30° lattice directions. Adjacent sectors share the same ring vertices. Each course begins at the preceding course's top height and outer/inner radii, so there is no vertical or radial gap in the declared profile.

| Course | Z bottom–top (mm) | Outer radius bottom→top (mm) | Inner radius bottom→top (mm) |
|---:|---:|---:|---:|
| 1 | 0–450 | 5000→5000 | 4500→4500 |
| 2 | 450–900 | 5000→4900 | 4500→4400 |
| 3 | 900–1350 | 4900→4750 | 4400→4250 |
| 4 | 1350–1800 | 4750→4550 | 4250→4050 |
| 5 | 1800–2250 | 4550→4300 | 4050→3800 |
| 6 | 2250–2700 | 4300→4000 | 3800→3500 |
| 7 | 2700–3150 | 4000→3650 | 3500→3150 |
| 8 | 3150–3600 | 3650→3250 | 3150→2750 |
| 9 | 3600–4050 | 3250→2800 | 2750→2300 |
| 10 | 4050–4500 | 2800→2300 | 2300→1800 |
| 11 | 4500–4950 | 2300→1750 | 1800→1250 |
| 12 | 4950–5400 | 1750→1200 | 1250→700 |
| Crown | 5400–5700 | 1200 flat cap | 300 mm diameter open vent |

The clear base diameter is 9000 mm. The shell aperture is 1800 × 2400 mm; the tunnel clear opening is 1800 × 2200 mm. The crown is closed away from its vent.

## Traversal and articulation evidence

`delivery/igloo/source_test.py` checks the exact lattice, course continuity, clear base, actual entry and vent rays, tunnel/door dimensions, furniture keep-out bounds, and the smaller storage dome's own entry ray. Its export regression also applies the exporter's exact rebasing path and rejects zero normals.

`delivery/igloo/assembly_test.py` casts a standing-height ray from outside along the real entry radial. The closed leaf intersects the ray. Posing the actual `inner_door_hinge` to 95° clears the ray. Furniture provides a 225 mm step to a 450 mm sleeping platform, and the cold-storage niche is open-fronted.

Source-side numerical cap slivers were removed only after all aperture booleans. This preserves the declared profiles and apertures while preventing zero normals after exporter rebasing.

## External validation and visual inspection

Khronos glTF-Validator 2.0.0-dev.3.10 reports all six GLBs as VALID: **6 files, 0 errors, 0 tool failures**. Unsupported-extension and unused-UV notices remain informational, with zero warnings. Full output is in `khronos_validation.txt`.

The following 1200 × 900 source renders were generated and visually inspected:

- `exterior.png`: tapered twelve-sector shell, crown vent, tunnel, and closed exterior door.
- `interior.png`: raised sleeping platform/step, open niche, and enclosing courses.
- `door_open.png`: actual 95° leaf pose and clear entry sightline.

## Commands and results

```bash
.venv-sand3d/bin/python delivery/igloo/source_test.py
# Ran 7 tests: OK

.venv-sand3d/bin/python delivery/igloo/assembly_test.py
# Ran 2 tests: OK

.venv-sand3d/bin/python delivery/igloo/build_delivery.py
# 6 focused builds: PASS

.venv-sand3d/bin/python delivery/igloo/render_delivery.py
# 3 renders: PASS

GLTF_DIR="$PWD/delivery/igloo" REPORT_OUT="$PWD/delivery/igloo/khronos_validation.txt" bash tools/validate_external.sh
# ALL FILES VALID: 6 files, 0 errors
```

Machine-readable export measurements are in `build_receipt.json`.

## Coordinator integration gates

- The six-fragment entries are merged into `sand3d/queue.json` and marked `ok: true` only after the central gates passed.
- `sand3d/build_and_check.py --only <6 igloo ids>` plus the seven stair ids: **13/13 combined PASS**, exact authored/world dimensions, and **13/13 Khronos VALID**. Combined receipt: `out_sand3d/receipts/igloo_stairs_build.txt`.
- `sand3d/c12_gate.py --only <the same 13 ids>`: **13/13 combined PASS**. Receipt: `out_sand3d/receipts/igloo_stairs_c12.txt`.
- Coordinator reran the focused tests: **7/7 source + 2/2 assembly PASS**. Exterior, interior, and open-door renders were independently reviewed.

## Remaining integration gates

KHR3 reload/runtime, physics, live interaction, and a production assembly-recipe traversal remain for the integrated runtime. The central per-piece gate does not claim those proofs.
