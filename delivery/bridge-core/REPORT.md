# WO-C12-017 — Shared bridge core

## Module table

| Module | Contract |
| --- | --- |
| `c12_bridge_deck_3x6` | 3000 mm road width, 6000 mm span, 400 mm crown, expansion joints, road centerline metadata |
| `c12_bridge_sidewalk_750x6000` | Separate 750 mm edge, 400 mm walking surface, central curb with 600 mm free transitions at both ends |
| `c12_bridge_fence_6m` | Continuous outer rails and regular posts; separate from vehicle and pedestrian surfaces |
| `c12_bridge_curb_transition_750x1500` | Flush pedestrian surface with a tapering curb only |
| `c12_bridge_pier_3x3` | Stackable 3000 mm pier course with steel collars |
| `c12_bridge_pile_cap_6x3` | 600 mm cap with declared bearing plates |
| `c12_bridge_bearing_750` | 200 mm elastomeric bearing with separate steel plates |
| `c12_bridge_pylon_*` | Stackable legs, outer side-plane cross-braced courses, and a cap with three cable/truss mounts |
| `c12_bridge_foot_deck_1500x6000` | Optional pedestrian-only narrow deck |

The shared recipe in `sand3d/recipes/bridge/bridgeCore.json` defines a three-span assembly with span centres at −6000, 0, and +6000 mm and four support stations. All spans use the same road tangent and 400 mm deck/sidewalk datum. Piers, caps, bearings, and pylons are repeated bounded modules; no oversized bridge piece is registered.

Registration is in `sand3d/queue_fragments/WO-C12-017.json`, a JSON array. The shared queue and fragment now declare the corrected 6000 × 3000 × 3000 mm pylon-brace envelope; manifests were not edited.

## Visual and assembly evidence

Central integration previously reported merged module build + Khronos VALID 33/33 and C12 PASS 33/33. `assembly_evidence.py` composed the three-span scene from the current module GLBs. `bridge_core_three_span.glb` contains 35 instances and is Khronos VALID with 0 errors and 0 warnings; see `assembly_audit.json`, five inspected preview PNGs, `visual_receipt.md`, and `out_sand3d/receipts/wo_c12_017_assembly_khronos.txt`.

The corrected source audit **passes**. Each support stack has pier courses at −6800…−3800 and −3800…−800 mm, a cap at −800…−200 mm, bearings at −200…0 mm, and deck underside at 0 mm. Pier/cap, cap/bearing, and bearing/deck contact gaps are all 0 mm. Cap/bearing overlap is 0 mm, externally visible bearing height is 200 mm, and lowest support geometry is −6800 mm. The three 6 m spans, 18 m deck, four support stations, eight bearings, 400 mm road/sidewalk datums, 0 mm seam steps, and tangent dot 1.0 are unchanged.

`delivery/bridge-core/assembly_contract_test.py` records the support and drawbridge source regressions; all five tests pass. The pre-fix failure is retained in `out_sand3d/receipts/wo_c12_assembly_contract_red.txt` and the passing result in `wo_c12_assembly_contract_green.txt`.

No live car/player traversal, KHR runtime reload, runtime physics collision sweep, resource-stability test, or controller interlock proof is claimed.
