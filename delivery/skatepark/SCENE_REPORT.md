# SCENE_REPORT.md — THPS × C12 Skatepark, Warehouse Roll-In & Roadside Gas Plaza (`c12_scene_skatepark.glb`)

**Date:** 2026-11-23 · **Source:** `sand3d/programs/c12_scene_skatepark.py` · **Builder:** `sand3d/build_skatepark_scene.py` · **Output:** `out_sand3d/c12_scene_skatepark.glb` (`2,591,092` bytes)

## Overview

A walkable and driveable $3.0\text{ m}$ **THPS × C12 Modular Skatepark, Warehouse Roll-In, School II Courtyard, and Longline Roadside Service Station** assembled on the exact $\mathbb{Z}[1/2, \sqrt{3}]$ C12 lattice with zero tile-seam gaps and `trimesh` concave physics colliders:

- **THPS1 Warehouse Roll-In Chute & Secret Room Glass Arch ($y = 12.0\text{ m}$):** `skate_rollin_channel_3x3.glb` ($3.0\times 3.0\times 3.0\text{ m}$, twin $3.0\text{ m}$ vert quarter-pipe cheeks flanking an $1800\text{ mm}$ S-curve cosine roll-in chute under a semi-transparent cyan `secret_room_glass` arch), flanked by two full-storey `skate_qp_tall_3x3` vert walls.
- **North Clover / Pool Bowl + $90^\circ$ Outside Hip ($9\times 6\text{ m}$):** Enclosed by `skate_bowl_corner_sq_3x3` ($90^\circ$ inside bowl pockets), **`skate_bowl_hip_sq_3x3.glb`** ($90^\circ$ outside hip corner for $45^\circ$ hip transfers), `skate_qp_3x3`, `skate_qp_tall_3x3`, and `found_sq_3x3` flat bottoms.
- **Spine Transfer & THPS School II Street Courtyard:** `skate_spine_3x3` (back-to-back double transition) + **`skate_stairs_hubba_rail_3x3.glb`** (7-stair drop from $1500\text{ mm}$ deck to $200\text{ mm}$ floor with twin sloped dark-granite hubba ledges and a yellow down-rail) + **`skate_kinked_rail_table_3x3.glb`** (yellow flat-down-flat kinked grind rail + timber-and-steel schoolyard picnic table) + `skate_funbox_ledge_3x3` + `skate_rail_flat_3x3`.
- **THPS Warehouse $6\times 3\text{ m}$ Big Halfpipe & Hovering Secret VHS Tapes:** **`skate_halfpipe_channel_6x3.glb`** ($6.0\times 3.0\times 1.5\text{ m}$ opposing quarter-pipes across a $2.2\text{ m}$ flat bottom) with two **`prop_thps_secret_tape.glb`** holo-cassettes (`tape_spin` live revolute joint + STEP animation) hovering above the halfpipe channel and spine transfer!
- **C12 $60^\circ$ Triangle Honeycomb Bowl & Volcano Annex:** `skate_bowl_corner_tri_3m` + **`skate_volcano_tri_3m.glb`** (3-sided equilateral C12 volcano launch ramp) + `found_tri_3m` ($3000 \times 2598.076\text{ mm}$) snapped flush along the East edge at $x = 7500 + 750\sqrt{3}\text{ mm}$ (`8799.038 mm`).
- **Roadside Petrol Forecourt & Pro-Shop (`@khr3/assets` `VAULT_CITY` Complete):** Highway (`R_Straight_6x6`, `R_Crosswalk_6x6`) + wide vehicle driveway curb cuts (`S_Driveway_3x6.glb`) leading under `gas-canopy-roof.glb` (`6.0 × 3.0 × 4.2 m`) with `gas-pump-twin.glb`, `neon-petro-sign.glb`, `L_LightPole_12gon.glb`, and an enterable 2-bay Skate Pro-Shop & Rollup Service Garage (`wall_shopfront_open` + `wall_garage_rollup` with live `shutter_raise` prismatic joint).
- **Rides (< 500 Tris Each, Toolgun & IK Ready):** 2× `prop_skateboard.glb` (`368` tris, `3.5 kg`) and 2× `prop_scooter.glb` (`236` tris, `4.5 kg`).

## Verification (`sand3d/build_skatepark_scene.py`)

- **Nodes / Colliders**: `212` nodes, `212` colliders
- **Physics Joints / Animations**: `5` live `KHR_physics_rigid_bodies` joints (`10` STEP open/close animations: `shutter_raise`, `lid_left`, `lid_right`, and 2× `tape_spin`)
- **Triangles**: `23,184` triangles (`2,591,092` bytes)
- **World Extents**: `x [-12.00, 10.10] m`, `y_gl [0.00, 5.55] m` (floor `Y = 0.000 m`), `z_gl [-13.50, 10.10] m`
- **Khronos `glTF-Validator`**: **`VALID`** (`0` errors)
