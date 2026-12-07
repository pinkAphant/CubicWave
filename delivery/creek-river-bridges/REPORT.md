# WO-C12-018 — Creek and river crossings

## Creek

`creekCrossing.json` composes one shared 6 m deck bay and two 1.5 m approaches for a 9 m-class crossing inside a 6 m nominal bank width. Timber/stone abutments support both ends. Road crown and both sidewalks remain at 400 mm through the full crossing; no approach step or invisible ramp is authored.

## River

`riverCrossing.json` composes five shared 6 m spans, two 6 m approaches, four independent pier stations, and two bank abutments. Every span repeats the WO-C12-017 deck, two sidewalks, and two outer fences. Each support station repeats a cap, two stacked pier courses, and two bearings. The recipe declares 6000 mm clearance below the deck support datum.

Both recipes serialize integer-millimetre C12 positions and yaw indices, plus `@khr3/roads` centerlines and bidirectional traversal contracts. Registration for the new creek/river pieces is in `sand3d/queue_fragments/WO-C12-018.json`, a JSON array.

## Visual and assembly evidence

Central integration previously reported merged module build + Khronos VALID 33/33 and C12 PASS 33/33. The creek and river scenes were composed from current module GLBs. `creek_full_crossing.glb` has 9 instances and `river_full_crossing.glb` has 49; both are Khronos VALID with 0 errors and 0 warnings. Five preview PNGs, separate audit JSONs, `visual_receipt.md`, and `out_sand3d/receipts/wo_c12_018_assembly_khronos.txt` record the evidence.

Creek source audit **passes**: 9 m road, one span, two approaches, two abutments, 400 mm road/sidewalk datums, 0 mm bank-seam steps, and declared 2800 mm clearance. River source audit also **passes**: 42 m road, five spans, two approaches, four internal support stations plus two abutments, 0 mm deck steps, and declared 6000 mm clearance.

The river support correction matches the bridge core: caps at −800…−200 mm, pier courses at −3800…−800 and −6800…−3800 mm, and bearings at −200…0 mm. Cap/bearing overlap is 0 mm, externally visible bearing height is 200 mm, all three vertical contact gaps are 0 mm, and lowest support geometry is −6800 mm. The 400 mm road datum and module dimensions are unchanged.

No live car/player traversal, KHR runtime reload, runtime physics collision sweep, resource-stability test, or controller interlock proof is claimed.
