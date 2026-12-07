# REPORT.md — Day 002, Corridor & Room Variants (WORK ORDER 001 §12)

**Date:** 2026-11-22 · **Tool:** Sand3D (`sand3d` 1.6.3 over bpy 5.2) · **Pieces:** 24
(family `station_rooms`) · Part of the full suite: **PASS all 181, Khronos VALID × 181**

All pieces live on the 3.0 m grid: floor/ceiling slabs 200 mm, walls 200 mm, mouths 2600 mm
wide, doorways 1200 × 2100 (lintel bases at z ≥ 2100 keep the walkthrough standard). Same
palette and gate contract as Day 001; triangle budgets enforced by the gate.

| File | Measured (m) | Tris | Collision | Pass |
| --- | --- | --- | --- | --- |
| `ss_corridor_straight_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 72 (≤120) | 6 colliders | ✅ |
| `ss_corridor_end_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 108 (≤120) | 9 colliders, hazard band | ✅ |
| `ss_corridor_l_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 60 (≤120) | 5 colliders | ✅ |
| `ss_corridor_t_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 60 (≤120) | 5 colliders | ✅ |
| `ss_corridor_cross_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 72 (≤120) | 6 colliders | ✅ |
| `ss_corridor_door_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 108 (≤350) | 9 colliders, doorway core clear | ✅ |
| `ss_corridor_window_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 96 (≤350) | 7 colliders, pane collider-free | ✅ |
| `ss_corridor_cab_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 132 (≤250) | 11 colliders, doors/handles proud | ✅ |
| `ss_corridor_service_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 124 (≤250) | 9 colliders, conduit + brackets | ✅ |
| `ss_floor_ramp_3x3x0.3.glb` | 0.300 × 3.000 × 3.000 | 72 (≤120) | 6 box colliders (stepped wedge) | ✅ |
| `ss_stairs_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 156 (≤350) | 13 colliders, 8 steps × 375 mm rise | ✅ |
| `ss_room_cell_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 72 (≤120) | 6 colliders | ✅ |
| `ss_room_cell_door_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 132 (≤350) | 11 colliders | ✅ |
| `ss_room_cell_window_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 120 (≤350) | 9 colliders, pane collider-free | ✅ |
| `ss_room_open_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 48 (≤120) | 4 colliders | ✅ |
| `ss_room_open_corner_3x3x3.glb` | 3.000 × 3.000 × 3.000 | 60 (≤120) | 5 colliders, orange stanchion | ✅ |
| `ss_wall_pillar_0.4x0.4x3.glb` | 0.400 × 0.400 × 3.000 | 84 (≤120) | 3 colliders | ✅ |
| `ss_wall_rail_3x0.2x1.glb` | 0.200 × 1.000 × 3.000 | 48 (≤120) | 4 colliders | ✅ |
| `ss_wall_glass_3x0.2x3.glb` | 0.200 × 3.000 × 3.000 | 72 (≤120) | 3 colliders, pane collider-free | ✅ |
| `ss_floor_grate_3x3x0.2.glb` | 0.200 × 3.000 × 3.000 | 84 (≤120) | 7 colliders, sunken slat deck | ✅ |
| `ss_ceiling_light_grid_3x3x0.2.glb` | 0.200 × 3.000 × 3.000 | 60 (≤120) | 1 collider, strips collider-free | ✅ |
| `ss_ceiling_hatch_3x3x0.2.glb` | 0.200 × 3.000 × 3.000 | 92 (≤120) | 3 colliders, lid recessed | ✅ |
| `ss_ceiling_duct_3x3x0.2.glb` | 0.200 × 3.000 × 3.000 | 48 (≤120) | 4 colliders | ✅ |
| `ss_wall_recess_3x0.2x3.glb` | 0.200 × 3.000 × 3.000 | 52 (≤120) | 3 colliders, niche + shelf | ✅ |

Notes: corridor/room sections are static kinematic architecture (box/trimesh-free — all implicit
boxes, 12 tris each). The ramp is a stepped wedge (6 × 50 mm rises) so colliders stay exact
boxes. Previews: `preview/s3d_ss_corridor_*.png`, `s3d_ss_room_*.png`, `s3d_ss_wall_*.png`,
`s3d_ss_floor_*.png`, `s3d_ss_ceiling_*.png`, `s3d_ss_stairs.png`.

```bash
.venv-sand3d/bin/python sand3d/build_and_check.py --only ss_corridor_straight,ss_corridor_door,ss_room_cell,ss_stairs
npx gltf-validator delivery/day-002/ss_corridor_door_3x3x3.glb
```
