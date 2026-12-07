# SCENE_REPORT.md — C12 City Block (`c12_scene_city.glb`)

**Date:** 2026-11-22 · **Source:** `sand3d/programs/c12_scene_city.py` · **Builder:** `sand3d/build_city_scene.py` · **Output:** `out_sand3d/c12_scene_city.glb` (`6,252,140` bytes)

## Overview

A walkable multi-story C12 City Block (`Shinobi PS2 × Dreamcast++ / NoFog`) assembled on the $3.0\text{ m}$ (`3000 mm`) C12 grid:

- **Road-First Network**: 4-way $6\times 6\text{ m}$ intersection (`road_intersect_6x6`) + 4 zebra crosswalks (`road_crosswalk_6x6`) + north/south avenue segments (`road_straight_6x6`) + 4 cyclotomic 12-gon sidewalk corners (`sidewalk_corner_r3`) + accessible curb ramps (`sidewalk_ramp_3x6`) and curbed sidewalks (`sidewalk_3x6`).
- **NW Block — 2-Storey Shinobi Neo-Edo Shrine & Shoji Teahouse**: Walkable `wall_neon_shrine_gate` + `wall_shoji_sliding_door` (`shoji_slide_l` and `shoji_slide_r` prismatic joints live) + `wall_shrine_lacquer` + `wall_shoji_lattice` + `wall_obsidian_steel`, topped by an upper floor with cantilevered `wall_shinobi_balcony` and `wall_curved_eave_parapet`.
- **NE Block — 2-Storey Dreamcast Civic / Azure Curtain Tower**: Walkable `wall_marquee_lobby` + `wall_curtain_azure` + `wall_brutalist_ribbed` + `wall_tower_pilaster` + `wall_tower_ribbon_win`.
- **Elevated Glass Skywalk**: Spans across the north avenue at $z = 3400\text{ mm}$ (`floor_sq_3x3` + `wall_skywalk_glass`) connecting the NW Shinobi upper deck and NE Dreamcast Tower upper deck.
- **SW Block — Streamline Moderne Chrome Diner & Arcade**: `wall_diner_chrome` + walkable `wall_shopfront_open` + `wall_alley_service` + `wall_civic_brick_red`, furnished with `prop_diner_booth`, `prop_arcade_cabinet`, and `vice_jukebox_neon`.
- **SE Block — Industrial Rollup Garage & Service Bay**: `wall_garage_rollup` (`shutter_raise` prismatic joint live) + `wall_gas_station_bay` + `wall_corrugated_steel`, furnished with `prop_workbench_tier2`, `prop_tool_cupboard` (2 revolute doors), and `prop_steel_barrel`.
- **Street Furniture**: 4 Art Deco streetlamps (`vice_streetlamp_deco`), 2 palm planters (`vice_palm_planter`), `vice_payphone_booth`, `prop_vending_soda`, `prop_vending_snack` (`pickup_flap` joint), and `vice_dumpster_hinged` (2 revolute lids).

## Verification (`sand3d/build_city_scene.py`)

- **Nodes / Colliders**: `328` nodes, `328` colliders
- **Physics Joints / Animations**: `8` live `KHR_physics_rigid_bodies` joints (`16` STEP open/close animations)
- **Triangles**: `57,724` triangles (`6,252,140` bytes)
- **World Extents**: `x [-10.35, 9.13] m`, `y_gl [0.00, 6.70] m` (floor `Y = 0.000 m`), `z_gl [-18.00, 15.00] m`
- **Khronos `glTF-Validator`**: **`VALID`** (`0` errors)
