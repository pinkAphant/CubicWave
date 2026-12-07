# SCENE_REPORT.md — Decks 3+4, two-deck stack with ladder shaft

**Date:** 2026-11-22 · **Source:** `sand3d/programs/ss_scene_decks.py` · **Builder:**
`sand3d/build_scene.py` · **Output:** `ss_scene_decks.glb`
(1,049,652 bytes)

Deck 3 (base, z = 0) is the full crew-quarters deck. Deck 4 (one 3000 mm module up) is a
lighter outfit — the same corridor ring + courtyard skylight, four ceiling fixtures, crates
and a planter, roof solar on two wings. Both courtyards are open 3 × 3 shafts, so **two
ss_ladder pieces (3000 mm = exactly one module) stand in the shaft** connecting the decks:
climb z 0 → 3000 and step onto Deck 4's walkway.

**Verified** (`sand3d/build_scene.py`): 304 nodes, 304 colliders, 7300 triangles; world
extents from the shipped bytes x [−7.5, 10.5] m, y_gl [0, 6.1] m (floor 0, Deck-4 roof solar
6.1), z_gl [−13.5, 7.5] m; no scale keys, no `.NNN` names; physics joints `hatch_hinge` +
`locker_hinge` with STEP open/close animations; official Khronos glTF-Validator **VALID**.

**Inventory (71 placements):** bed_bunk_lower ×2, bed_medic ×1, bench ×3, canister_fuel ×1, chair ×1, console_bedside ×1, console_holo ×1, corridor_door ×6, corridor_end ×1, corridor_l ×8, corridor_window ×2, crate_small ×5, hatch_airlock ×1, ladder ×3, light_fixture ×12, locker ×1, monitor_panel ×1, plant_hydro ×3, rack_cargo ×1, rack_food ×1, room_cell_door ×3, room_open ×3, solar_panel ×6, stool ×2, table_mess ×1, tank_oxygen ×1

Previews: `preview/s3d_scene_decks.png`. Rebuild: `.venv-sand3d/bin/python sand3d/build_scene.py`.
