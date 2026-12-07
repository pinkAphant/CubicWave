# SCENE_REPORT.md — Deck 3, assembled crew-quarters station scene

**Date:** 2026-11-22 · **Source:** `sand3d/programs/ss_scene_deck3.py` (PLACEMENTS = single
source of truth) · **Builder:** `sand3d/build_scene.py` · **Output:** `ss_scene_deck3.glb`
(765,308 bytes)

The full Day-001..003 kit composed into one walkable deck: a 3×3-tile corridor ring (four L
corners, a viewport corridor, three door corridors) around an open courtyard garden, with an
airlock vestibule east (`ss_corridor_end` + `ss_hatch_airlock`), a med bay west (open room +
sealed cell), a mess room north (open room) leading to a bunk room (sealed cell), and a cargo
bay south (open room + sealed tank store). Furniture, ceiling fixtures and flat roof solar
placed per tile.

**Verified** (`sand3d/build_scene.py`, same contract as the per-piece gate):
- glb parses, 0 errors; official Khronos glTF-Validator: **VALID**
- 218 nodes, 218 colliders (all implicit boxes / ≤ 28-tri octagon hulls), 5332 triangles
- world extents recomputed from the shipped bytes: x [−7.5, 10.5] m, y_gl [0, 3.1] m
  (floor at 0, roof solar at 3.1), z_gl [−13.5, 7.5] m — matches the placement design
- no node scale keys, no `.NNN` names, physics joints: `hatch_hinge` + `locker_hinge`
  (STEP open/close animations ×2), KHR select-to-toggle wired
- scene pieces export as static kinematic architecture with per-part colliders; prop PIECE_META
  (dynamic masses) applies to the stand-alone piece files, not the composed scene

**Inventory (52 placements):** bed_bunk_lower ×2, bed_medic ×1, bench ×3, canister_fuel ×1, chair ×1, console_bedside ×1, console_holo ×1, corridor_door ×3, corridor_end ×1, corridor_l ×4, corridor_window ×1, crate_small ×3, hatch_airlock ×1, ladder ×1, light_fixture ×8, locker ×1, monitor_panel ×1, plant_hydro ×2, rack_cargo ×1, rack_food ×1, room_cell_door ×3, room_open ×3, solar_panel ×4, stool ×2, table_mess ×1, tank_oxygen ×1

Previews: `preview/s3d_scene_deck3.png` (exterior), `preview/s3d_scene_deck3_top.png` (plan).
Rebuild: `.venv-sand3d/bin/python sand3d/build_scene.py`

## Placements

| # | Piece | Authored position (x, y) mm | rz | base z |
| --- | --- | --- | --- | --- |
| 1 | `ss_corridor_l` | (0, 0) | -90° | 0 |
| 2 | `ss_corridor_window` | (3000, 0) | 0° | 0 |
| 3 | `ss_corridor_l` | (6000, 0) | 0° | 0 |
| 4 | `ss_corridor_door` | (6000, 3000) | -90° | 0 |
| 5 | `ss_corridor_l` | (6000, 6000) | 90° | 0 |
| 6 | `ss_corridor_door` | (3000, 6000) | 0° | 0 |
| 7 | `ss_corridor_l` | (0, 6000) | 180° | 0 |
| 8 | `ss_corridor_door` | (0, 3000) | 90° | 0 |
| 9 | `ss_corridor_end` | (9000, 3000) | 0° | 0 |
| 10 | `ss_hatch_airlock` | (8100, 3000) | 90° | 0 |
| 11 | `ss_room_open` | (3000, 9000) | 90° | 0 |
| 12 | `ss_room_cell_door` | (3000, 12000) | -90° | 0 |
| 13 | `ss_room_open` | (-3000, 3000) | 0° | 0 |
| 14 | `ss_room_cell_door` | (-6000, 3000) | 0° | 0 |
| 15 | `ss_room_open` | (3000, -3000) | 90° | 0 |
| 16 | `ss_room_cell_door` | (3000, -6000) | 90° | 0 |
| 17 | `ss_table_mess` | (3000, 9000) | 0° | 0 |
| 18 | `ss_bench` | (2100, 9000) | 90° | 0 |
| 19 | `ss_bench` | (3900, 9000) | 90° | 0 |
| 20 | `ss_console_holo` | (3000, 9900) | 0° | 0 |
| 21 | `ss_chair` | (3650, 8450) | 180° | 0 |
| 22 | `ss_stool` | (2400, 8450) | 0° | 0 |
| 23 | `ss_plant_hydro` | (1850, 10150) | 0° | 0 |
| 24 | `ss_light_fixture` | (3000, 9000) | 0° | 2800 |
| 25 | `ss_bed_bunk_lower` | (3000, 11250) | 90° | 0 |
| 26 | `ss_bed_bunk_lower` | (3000, 12500) | 90° | 0 |
| 27 | `ss_locker` | (3000, 13050) | 0° | 0 |
| 28 | `ss_light_fixture` | (3000, 12000) | 0° | 2800 |
| 29 | `ss_bed_medic` | (-3000, 3000) | 0° | 0 |
| 30 | `ss_console_bedside` | (-1900, 2100) | 0° | 0 |
| 31 | `ss_monitor_panel` | (-1900, 4260) | 180° | 0 |
| 32 | `ss_light_fixture` | (-3000, 3000) | 0° | 2800 |
| 33 | `ss_rack_cargo` | (2000, -3000) | 90° | 0 |
| 34 | `ss_rack_food` | (3700, -3000) | 0° | 0 |
| 35 | `ss_crate_small` | (2400, -2100) | 0° | 0 |
| 36 | `ss_crate_small` | (3900, -2100) | 0° | 0 |
| 37 | `ss_canister_fuel` | (3000, -3900) | 0° | 0 |
| 38 | `ss_tank_oxygen` | (3900, -3900) | 0° | 0 |
| 39 | `ss_ladder` | (4250, -3000) | 90° | 0 |
| 40 | `ss_light_fixture` | (3000, -3000) | 0° | 2800 |
| 41 | `ss_crate_small` | (8600, 2200) | 0° | 0 |
| 42 | `ss_light_fixture` | (9000, 3000) | 0° | 2800 |
| 43 | `ss_light_fixture` | (3000, 0) | 0° | 2800 |
| 44 | `ss_light_fixture` | (6000, 6000) | 0° | 2800 |
| 45 | `ss_light_fixture` | (0, 6000) | 0° | 2800 |
| 46 | `ss_solar_panel` | (3000, 12000) | 0° | 3000 | (rx=90)
| 47 | `ss_solar_panel` | (3000, -6000) | 0° | 3000 | (rx=90)
| 48 | `ss_solar_panel` | (-6000, 3000) | 0° | 3000 | (rx=90)
| 49 | `ss_solar_panel` | (3000, 3000) | 0° | 0 | (rx=90)
| 50 | `ss_plant_hydro` | (2400, 2500) | 0° | 100 |
| 51 | `ss_stool` | (3600, 2600) | 0° | 100 |
| 52 | `ss_bench` | (3000, 3400) | 0° | 100 |
