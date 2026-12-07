# WO-C12-014 — Marina pile docks

## Shipped source contract

- Rectangular 3 m × 3 m and 3 m × 6 m deck bays share a 200 mm deck cassette: a 120 mm frame and 80 mm walking planks.
- Complete water bays are bounded four-pile modules. `pile_sw`, `pile_se`, `pile_nw`, and `pile_ne` are the only structural corner piles. Each has an independent adjustable screw foot and a bed pad.
- Underwater side X-braces and transverse headstocks use convex-hull collision. The recipe places bed feet at −2000 mm and deck tops at +800 mm relative to water, leaving 2000 mm of visible underwater embedment.
- `dock_shore_root` is the only C12 snapping boundary. Its root pose is zero translation, yaw 0, with exact integer-millimetre sockets at Y = ±1500 mm and deck elevation 200 mm.
- The gangway rises exactly 600 mm over a 3000 mm run. Its lower and upper walking surfaces meet the 200 mm shore and 800 mm water datums with no authored lip.
- Cleats, an eight-rung hooked ladder, and rubber bumpers are separate reusable fittings. End, T, and finger modules remain bounded pieces rather than a single marina mesh.

## Marina assembly

`dock_marina_assembly.py` and `sand3d/recipes/marine/dockRecipes.json` compose shore, gangway, straight, T, and two finger bays. The water-side group rotates 17° about its declared pivot. Its serialized Sand3D quaternion is `[0, 0, sin(8.5°), cos(8.5°)]`; the runtime Y-up equivalent is also recorded. Only the water group uses SO(3). A pure-C12 claim at 17° is explicitly invalid.

## Registration and validation status

Registration is in `sand3d/queue_fragments/WO-C12-014.json`, a JSON array. The shared queue and manifests were not edited.

## Visual and assembly evidence

Central integration reports merged module build + Khronos VALID 33/33 and C12 PASS 33/33. `marina_shipped_modules.glb` composes 7 shipped-module instances and is Khronos VALID with 0 errors and 0 warnings. Evidence is in `assembly_audit.json`, three inspected preview PNGs, `visual_receipt.md`, and `out_sand3d/receipts/wo_c12_014_assembly_khronos.txt`; no gated asset geometry was rebuilt.

Source audit **passes**: five water frames, 20 declared structural piles, waterline 0 mm, bed −2000 mm, shore deck +200 mm, water deck +800 mm, gangway run/rise 3000/600 mm, 0 mm endpoint lips, and 0 mm repeated-bay deck step. The water group retains SO(3) yaw 17° about its declared pivot.

No live player traversal, KHR runtime reload, runtime physics collision sweep, resource-stability test, or controller interlock proof is claimed.
