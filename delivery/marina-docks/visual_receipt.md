# WO-C12-014 visual and assembly receipt

## Evidence and source audit

- `marina_shipped_modules.glb`: seven module instances composed from shipped `out_sand3d` GLBs using `dockRecipes.json`; no gated asset geometry was rebuilt. Bounds: `[-10360.974, -1500, -2000]` to `[7729.629, 15869.175, 1700]` mm.
- Three inspected previews: `marina_perspective.png`, `marina_underwater_side.png`, and `marina_deck_gangway_seam.png`.
- `assembly_audit.json`: source audit **pass**. Five water frames contain 20 declared structural piles; waterline is 0 mm, bed is −2000 mm, shore deck is +200 mm, and water deck is +800 mm.
- Gangway run/rise is 3000/600 mm with 0 mm endpoint lips and gaps; repeated-bay deck step is 0 mm. The water layout uses SO(3) yaw 17° about its declared pivot, not pure C12 snapping.
- Khronos: `marina_shipped_modules.glb` is VALID with 0 errors and 0 warnings. Full result: `out_sand3d/receipts/wo_c12_014_assembly_khronos.txt`.
- Central integration reports merged module build + Khronos VALID 33/33 and C12 PASS 33/33.

## Runtime limits

The 0 mm seam and deck-step results are analytic source/geometry checks. No live player traversal, KHR runtime reload, runtime physics collision sweep, resource-stability test, or controller interlock proof is claimed. The assembly GLB is visual evidence, not a replacement for the bounded module GLBs.
