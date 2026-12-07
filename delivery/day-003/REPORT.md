# REPORT.md — Day 003, Props: Beds, Tables, Consoles, Racks (WORK ORDER 001 §12)

**Date:** 2026-11-22 · **Tool:** Sand3D (`sand3d` 1.6.3 over bpy 5.2) · **Pieces:** 24
(family `station_props`) · Part of the full suite: **PASS all 181, Khronos VALID × 181**

Every prop is a free-standing dynamic body (`KHR_physics_rigid_bodies` motion + SI mass from
`PIECE_META`, `KHR_node_hoverability`/`KHR_node_selectability` + select-to-toggle wiring like the
rest of the kit). Screens/emitters are separate collider-free parts. Same gate contract and
palette; triangle budgets enforced by the gate.

| File | Measured (m) | Tris | Collision | Pass |
| --- | --- | --- | --- | --- |
| `ss_bed_bunk_lower_0.9x2x0.45.glb` | 0.450 × 0.900 × 2.000 | 128 (≤150) | dynamic, 55 kg | ✅ |
| `ss_bed_bunk_frame_0.9x2x1.8.glb` | 0.900 × 1.800 × 2.000 | 192 (≤250) | dynamic, 85 kg | ✅ |
| `ss_bed_medic_0.8x2x0.6.glb` | 0.600 × 0.800 × 2.000 | 140 (≤150) | dynamic, 45 kg | ✅ |
| `ss_bed_single_0.9x2x0.5.glb` | 0.500 × 0.900 × 2.000 | 140 (≤150) | dynamic, 50 kg | ✅ |
| `ss_table_mess_1.5x0.9x0.75.glb` | 0.750 × 0.900 × 1.500 | 80 (≤150) | dynamic, 38 kg | ✅ |
| `ss_table_lab_1.2x0.7x0.9.glb` | 0.700 × 0.900 × 1.200 | 92 (≤250) | dynamic, 65 kg | ✅ |
| `ss_table_standup_0.7x0.7x1.1.glb` | 0.700 × 0.700 × 1.100 | 100 (≤150) | dynamic, 28 kg | ✅ |
| `ss_table_coffee_0.6x0.4x0.4.glb` | 0.400 × 0.400 × 0.600 | 132 (≤150) | dynamic, 12 kg | ✅ |
| `ss_desk_work_1.2x0.6x0.75.glb` | 0.600 × 0.750 × 1.200 | 100 (≤250) | dynamic, 42 kg | ✅ |
| `ss_bench_1.2x0.4x0.45.glb` | 0.400 × 0.450 × 1.200 | 76 (≤150) | dynamic, 24 kg | ✅ |
| `ss_console_diag_0.6x0.5x1.1.glb` | 0.500 × 0.600 × 1.100 | 72 (≤250) | dynamic, 48 kg; screen collider-free | ✅ |
| `ss_console_bedside_0.4x0.3x0.5.glb` | 0.300 × 0.400 × 0.500 | 60 (≤150) | dynamic, 12 kg | ✅ |
| `ss_monitor_panel_0.5x0.08x0.4.glb` | 0.080 × 0.400 × 0.500 | 24 (≤150) | dynamic, 8 kg | ✅ |
| `ss_console_wall_0.6x0.15x0.9.glb` | 0.150 × 0.600 × 0.900 | 48 (≤150) | dynamic, 15 kg | ✅ |
| `ss_console_holo_0.5x0.5x1.2.glb` | 0.500 × 0.500 × 1.200 | 112 (≤250) | dynamic, 40 kg; holo emitter collider-free | ✅ |
| `ss_rack_cargo_1x0.6x2.glb` | 0.600 × 1.000 × 2.000 | 120 (≤250) | dynamic, 75 kg | ✅ |
| `ss_rack_food_0.6x0.4x1.8.glb` | 0.400 × 0.600 × 1.800 | 108 (≤250) | dynamic, 55 kg | ✅ |
| `ss_rack_tool_0.8x0.15x1.2.glb` | 0.150 × 0.800 × 1.200 | 108 (≤150) | dynamic, 18 kg | ✅ |
| `ss_rack_weapon_0.6x0.15x1.5.glb` | 0.150 × 0.600 × 1.500 | 84 (≤150) | dynamic, 16 kg | ✅ |
| `ss_rack_pipe_1.5x0.3x0.5.glb` | 0.300 × 0.500 × 1.500 | 112 (≤150) | dynamic, 30 kg | ✅ |
| `ss_rack_drawer_0.5x0.6x0.9.glb` | 0.500 × 0.600 × 0.900 | 84 (≤250) | dynamic, 45 kg | ✅ |
| `ss_chair_0.45x0.45x0.9.glb` | 0.450 × 0.450 × 0.900 | 96 (≤150) | dynamic, 8 kg | ✅ |
| `ss_stool_0.35x0.35x0.6.glb` | 0.350 × 0.350 × 0.600 | 76 (≤150) | dynamic, 6 kg | ✅ |
| `ss_plant_hydro_0.4x0.4x0.8.glb` | 0.400 × 0.400 × 0.800 | 84 (≤150) | dynamic, 14 kg; grow-light collider-free | ✅ |

All 24 props grab, lift and settle in any `KHR_physics_rigid_bodies` engine (Rapier-tested
pipeline). Previews: `preview/s3d_ss_bed_*.png`, `s3d_ss_table_*.png`, `s3d_ss_console_*.png`,
`s3d_ss_rack_*.png`, `s3d_ss_chair.png`, `s3d_ss_stool.png`, `s3d_ss_plant_hydro.png`.

```bash
.venv-sand3d/bin/python sand3d/build_and_check.py --only ss_bed_bunk_frame,ss_console_holo,ss_rack_cargo
npx gltf-validator delivery/day-003/ss_bed_bunk_frame_0.9x2x1.8.glb
```
