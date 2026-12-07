# WO-C12-019 visual and assembly receipt

## Evidence

- `drawbridge_seated.glb` and `drawbridge_open_75deg.glb`: 50 module instances composed from `drawbridgeCrossing.json`; actual joint nodes were posed after clearing imported animation actions. Bounds: `[-5250, -24000.002, -6600]` to `[3000, 24000.002, 11400]` mm.
- Six inspected previews: `drawbridge_seated.png`, `drawbridge_open_75deg.png`, `toll_door_closeup.png`, `toll_barrier_closeup.png`, `drawbridge_south_hinge.png`, and `drawbridge_clearance_state_overlay.png`.
- Both GLBs are Khronos VALID with 0 errors and 0 warnings. Full result: `out_sand3d/receipts/wo_c12_019_assembly_khronos.txt`.
- The regenerated leaf, pylon brace, and composed crossing GLBs are also Khronos VALID with 0 errors and 0 warnings in `out_sand3d/receipts/wo_c12_clearance_shared_khronos.txt`.
- The two changed bounded modules pass the current asset build gate and C12 gate 2/2. Central integration previously reported merged module build + Khronos VALID 33/33 and C12 PASS 33/33.

## Resolved source audit

`assembly_audit.json` records four fixed spans, two leaves, two approaches, four support stations, two pylons, six brace courses, closed road/sidewalk Z = 400 mm, leaf range 0…75°, lock travel 0…200 mm, and barrier range 0…90°. World hinge pivots are south `[0, -6000, 400]` and north `[0, 6000, 400]` mm. The south road tip moves from `[Y=0, Z=400]` mm at 0° to `[Y=-4447.086, Z=6195.555]` mm at 75°.

Source audit `pass` is **true**, with no assembly defects. All 36 leaf/group BVH samples have 0 triangle-overlap pairs. Minimum vertex-to-surface distances are 10.000229 mm against fixed/approach geometry, 10.000020 mm against supports, and 224.999905/224.999666 mm for south/north pylon groups. The total across all leaf, barrier, and door sweep rows is 0 overlap pairs.

The clearance correction uses raised trunnions, overhead side counterweight frames, outer side-plane pylon bracing, 10 mm leaf underside relief, 10 mm inner fixed-span expansion gaps, and inner fixed-fence centres at X = ±2500 mm. The fixed fence has 50 mm clearance to the leaf side envelope. Drawbridge cap elevations and the 400 mm road datum are unchanged.

Barrier/booth samples at 0/30/60/90° have 0 overlaps and minimum vertex-to-surface distance 1300.001144 mm. Door/booth non-jamb samples at 0/30/60/95° have 0 overlaps and minimum distance 19.999981 mm. Booth apertures are 900 × 2100 mm and 1400 × 900 mm. The barrier and all non-booth assets are hidden only for the booth close-up and restored afterward.

## Runtime limits

No live car/player traversal, KHR runtime reload or joint drive, runtime physics collision sweep, resource-stability test, or controller interlock proof is claimed. The seated and open GLBs are visual compositions, not replacements for the bounded module GLBs. The mechanism owner must retest runtime behaviors against the changed source and GLB paths.
