# WO-C12-019 — Twin-bascule drawbridge and toll crossing

## Composed crossing

`c12_drawbridge_crossing.py` and `drawbridgeCrossing.json` describe a 48 m crossing from four fixed 6 m bays, two 6 m bascule leaves, and two 6 m approaches. Supports, sidewalks, fences, pylon courses, caps, and sheaves are independent module instances. There is no monolithic huge-bridge shortcut.

Each leaf has a live `drawbridge_leaf_hinge` revolute joint with a 0…75° range. Its vehicle deck, sidewalks, outer fences, steel arms, masts, and concrete counterweights belong to the same moving body. The raised world-space hinge pivots are `[0, -6000, 400]` and `[0, 6000, 400]` mm. Side-mounted overhead counterweight frames replace the former low weights. The authored moving mass remains 24000 kg and explicitly includes the counterweights. Leaf dimensions are 4750 × 7000 × 6000 mm.

The inner fixed spans are centred at −9010 and +9010 mm, creating exact 10 mm expansion gaps at the leaf heels. Their fixed fences use X centres ±2500 mm, providing 50 mm clearance to the leaf's 2375 mm side envelope. Leaf deck and sidewalk undersides have 10 mm relief while the closed road and walking surfaces remain at 400 mm. Drawbridge cap elevations are unchanged.

Two seating rests carry live `drawbridge_lock_bolt` prismatic joints with 0…200 mm travel. Pylons use repeated 3 m courses with bracing confined to the outer side planes; the brace envelope is 6000 × 3000 × 3000 mm.

## Toll assets

The 3 m × 3 m booth has an actual 900 mm × 2100 mm personnel aperture with `toll_door_hinge`, a 1400 mm × 900 mm service aperture with `toll_window_slide`, separate wall-member collision, a roof, and an interior counter below the service opening. The lane barrier has a live `toll_barrier_hinge` and a counterweighted eight-segment boom.

## Runtime interlock

`threejs-khr-world/src/core/drawbridgeController.ts` drives the leaf, lock, and barrier joints through their KHR joint runtimes. Opening closes the physical lane barrier, withdraws both bolts, then opens both leaves. Closing seats both leaves, waits for coordinate stability, engages both bolts, then opens the lane barrier. `deckTraversable` is true only when closed and locked. A stalled leaf or bolt cannot release traffic.

Registration is in `sand3d/queue_fragments/WO-C12-019.json`, a JSON array. The shared queue and fragment now declare the revised 4750 × 7000 × 6000 mm leaf envelope; manifests were not edited.

## Visual and assembly evidence

Central integration previously reported merged module build + Khronos VALID 33/33 and C12 PASS 33/33. The changed leaf and pylon modules pass the current dimension/floor/Khronos build gate and C12 gate 2/2. `drawbridge_seated.glb` and `drawbridge_open_75deg.glb` contain 50 module instances with actual joint-node poses; both are Khronos VALID with 0 errors and 0 warnings. See `assembly_audit.json`, six inspected preview PNGs, `visual_receipt.md`, and `out_sand3d/receipts/wo_c12_019_assembly_khronos.txt`.

The source audit **passes** with no assembly defects. All 36 leaf/group samples at 0/15/30/45/60/75° have 0 BVH triangle-overlap pairs against fixed/approach, pylon, and support geometry. Minimum vertex-to-surface distances are 10.000229 mm for fixed/approach, 10.000020 mm for supports, and 224.999905/224.999666 mm for the south/north pylon groups. Barrier/booth and door/booth non-jamb samples retain 0 overlaps, with minimum distances 1300.001144 mm and 19.999981 mm respectively. These are source-level geometric results, not runtime physics results.

The south road tip moves from `[Y=0, Z=400]` mm at 0° to `[Y=-4447.086, Z=6195.555]` mm at 75°. The unchanged BVH groups, poses, and zero-overlap requirement are retained in `assembly_evidence.py`.

No live car/player traversal, KHR runtime reload or joint drive, runtime physics collision sweep, resource-stability test, or controller interlock proof is claimed. The mechanism owner must retest those runtime behaviors against the changed paths.
