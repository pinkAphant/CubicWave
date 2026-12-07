# WO-C12-018 visual and assembly receipt

## Creek

- `creek_full_crossing.glb`: nine shipped-module instances, one 6 m span, two 1.5 m approaches, two abutments, and 9 m full road length. Bounds: `[-3000, -4500, -3000]` to `[3000, 4500, 1600]` mm.
- Inspected previews: `creek_full_crossing.png` and `creek_support_underside.png`.
- `creek_full_crossing_assembly_audit.json`: source audit **pass**; 400 mm road/sidewalk datums, 0 mm bank-seam steps, tangent dot 1.0, and declared 2800 mm water clearance below deck.

## River

- `river_full_crossing.glb`: 49 module instances, five 6 m spans, two 6 m approaches, four internal support stations plus two abutments, eight bearings, and 42 m full road length. Bounds: `[-3000, -21000, -6800]` to `[3000, 21000, 1600]` mm.
- Inspected previews: `river_full_crossing.png`, `river_support_underside.png`, and `river_support_closeup.png`.
- `river_full_crossing_assembly_audit.json` records 0 mm span/approach steps and declared 6000 mm clearance below the deck support datum.
- Source audit `pass` is **true**, with no assembly defects. Caps occupy −800…−200 mm, bearings −200…0 mm, and pier courses −3800…−800 and −6800…−3800 mm. All eight bearings have 0 mm cap overlap and 200 mm externally visible height. Pier/cap, cap/bearing, and bearing/deck contact gaps are 0 mm.

## Validation and limits

Both assembly GLBs are Khronos VALID with 0 errors and 0 warnings. Full result: `out_sand3d/receipts/wo_c12_018_assembly_khronos.txt`. The scenes were composed from current `out_sand3d` GLBs; the river fix is placement-only and required no support-module GLB rebuild. Central integration previously reported merged module build + Khronos VALID 33/33 and C12 PASS 33/33.

No live car/player traversal, KHR runtime reload, runtime physics collision sweep, resource-stability test, or controller interlock proof is claimed.
