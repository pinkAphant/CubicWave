# WO-C12-017 visual and assembly receipt

## Evidence

- `assembly_evidence.py` instanced the current `out_sand3d` module GLBs from the corrected `bridgeCore.json` placements.
- `bridge_core_three_span.glb`: 35 module instances, three 6 m spans, 18 m deck, four support stations, and eight bearings. Bounds: `[-3000, -10500, -6800]` to `[3000, 10500, 1600]` mm.
- Five inspected previews: `bridge_core_perspective.png`, `bridge_core_top.png`, `bridge_core_underside.png`, `bridge_core_support.png`, and `bridge_core_socket_span_overlay.png`.
- `assembly_audit.json` records 400 mm road/sidewalk datums, 0 mm seam steps and gaps, tangent dot 1.0, 0 mm declared lateral bearing error, and lowest support geometry at −6800 mm.
- Khronos: `bridge_core_three_span.glb` is VALID with 0 errors and 0 warnings. Full result: `out_sand3d/receipts/wo_c12_017_assembly_khronos.txt`.
- Central integration previously reported merged module build + Khronos VALID 33/33 and C12 PASS 33/33.

## Resolved support placement

Source audit `pass` is **true**, with no assembly defects. Cap range is −800…−200 mm and each 200 mm bearing remains at −200…0 mm. Pier courses occupy −3800…−800 and −6800…−3800 mm. Cap/bearing overlap is 0 mm and externally visible bearing height is 200 mm for all eight bearings. Pier/cap, cap/bearing, and bearing/deck contacts are exact at 0 mm gap. The 400 mm road datum and all bounded support-module dimensions are unchanged.

## Runtime limits

No live car/player traversal, KHR runtime reload or joint drive, runtime physics collision sweep, resource-stability test, or controller interlock proof is claimed. The assembly GLB is visual evidence, not a replacement for the bounded module GLBs.
