# REPORT.md — Day 001, Space Station Kit (WORK ORDER 001)

**Date:** 2026-11-22 · **Tool:** Sand3D (`sand3d` 1.6.3 over bpy 5.2 in `.venv-sand3d`) ·
**Pieces:** 26 (24 of WORK ORDER 001 + 2 C12 triangle tiles per the repo's Step-14 plan)

Every piece is a deterministic Python program in `sand3d/programs/ss_*.py`, exported by
`sand3d/export_khr.py` (SI metres in the buffers, +Y up, +Z front, floor at Y=0, no node scale,
right-handed) and gated by `sand3d/build_and_check.py`. Full suite: **PASS all 181 pieces**
(74 `ss_*` across Days 001–003 + 107 existing), official Khronos glTF-Validator **VALID, 0
errors** on every file. Triangle budgets (Work Order §5) are now a **hard gate** (`tri_budget`
per queue row) and every piece passes.

## Acceptance (Work Order §10) — per-file results

| File | Measured (m) | Tris | Collision | Pass |
| --- | --- | --- | --- | --- |
| `ss_floor_tile_3x3.glb` | 0.200 × 3.000 × 3.000 | 96 (≤120) | 3 box colliders | ✅ |
| `ss_ceiling_tile_3x3.glb` | 0.200 × 3.000 × 3.000 | 60 (≤120) | 1 box collider | ✅ |
| `ss_floor_tri_3m.glb` | 0.200 × 2.598 × 3.000 | 110 (≤120) | box colliders (§6: tiles use boxes) | ✅ |
| `ss_ceiling_tri_3m.glb` | 0.200 × 2.598 × 3.000 | 80 (≤120) | 6 colliders | ✅ |
| `ss_wall_straight_3x3.glb` | 0.200 × 3.000 × 3.000 | 72 (≤120) | 4 box colliders | ✅ |
| `ss_wall_door_3x3.glb` | 0.200 × 3.000 × 3.000 | 72 (≤120) | 6 colliders, doorframe split, core clear | ✅ |
| `ss_wall_window_3x3.glb` | 0.200 × 3.000 × 3.000 | 92 (≤120) | 3 colliders, pane collider-free | ✅ |
| `ss_wall_corner_3x3.glb` | 3.000 × 3.000 × 3.000 | 40 (≤120) | 3 colliders | ✅ |
| `ss_wall_tjunction_3x3.glb` | 3.000 × 3.000 × 3.000 | 48 (≤120) | 4 colliders | ✅ |
| `ss_hatch_airlock.glb` | 0.300 × 1.400 × 2.400 | 132 (≤350) | 4 colliders; door hull = octagon prism, 28 tris (≤32 §6); `hatch_hinge` 0..90° outward, 55 kg | ✅ |
| `ss_pipe_straight_3m.glb` | 0.200 × 0.200 × 3.000 | 140 (≤250) | 3 colliders | ✅ |
| `ss_pipe_elbow_1x1.glb` | 0.200 × 1.000 × 1.000 | 140 (≤250) | 5 per-arm colliders, no void-spanning hulls | ✅ |
| `ss_pipe_tee_1x1.glb` | 0.200 × 1.000 × 1.000 | 168 (≤250) | 6 per-arm colliders, no void-spanning hulls | ✅ |
| `ss_tube_glass_3m.glb` | 0.800 × 0.800 × 3.000 | 168 (≤250) | 2 colliders, glass collider-free | ✅ |
| `ss_vent_grille_1x1.glb` | 0.200 × 1.000 × 1.000 | 120 (≤150) | 2 colliders, louvers collider-free | ✅ |
| `ss_crate_small_1m.glb` | 1.000 × 1.000 × 1.000 | 136 (≤150) | dynamic prop, 45 kg | ✅ |
| `ss_crate_large_1.5m.glb` | 1.500 × 1.500 × 1.500 | 180 (≤250) | dynamic prop, 120 kg | ✅ |
| `ss_container_half_3x1.5.glb` | 1.500 × 1.500 × 3.000 | 92 (≤250) | dynamic prop, 380 kg | ✅ |
| `ss_canister_fuel_1m.glb` | 0.500 × 0.500 × 1.000 | 120 (≤150) | dynamic prop, 65 kg; hull 28 tris | ✅ |
| `ss_tank_oxygen_1.2m.glb` | 0.400 × 0.400 × 1.200 | 148 (≤150) | dynamic prop, 28 kg; hull 28 tris | ✅ |
| `ss_jetpack.glb` | 0.300 × 0.500 × 0.700 | 324 (≤350) | dynamic prop, 18 kg; box colliders (§6 hull-or-box) | ✅ |
| `ss_console_terminal.glb` | 0.700 × 1.200 × 1.400 | 124 (≤250) | 3 colliders, `ScreenPlane` collider-free | ✅ |
| `ss_locker_2m.glb` | 0.500 × 0.600 × 2.000 | 200 (≤250) | `locker_hinge` 0..100° outward, 14 kg | ✅ |
| `ss_ladder_3m.glb` | 0.100 × 0.600 × 3.000 | 144 (≤250) | 1 box collider over the frame | ✅ |
| `ss_light_fixture.glb` | 0.200 × 0.200 × 0.800 | 92 (≤150) | 1 collider, emitter collider-free | ✅ |
| `ss_solar_panel_3m.glb` | 0.100 × 1.500 × 3.000 | 148 (≤250) | 3 colliders, busbars collider-free | ✅ |

Measured sizes are world-space glTF X × Y × Z recomputed from the shipped bytes (every node TRS
applied to every vertex), exact to ≤ 0.05 mm against the authored millimetre spec.

## Checklist mapping (Work Order §10)

- **Bounding box ±0.001 m** — ✅ tighter: authored ±0.5 mm, world ≤ ±0.05 mm, floor Y = 0 exact.
- **Pivot at bottom center** — ✅ origin at floor level, footprint centred on X (walls centred on
  the 200 mm mid-plane; `ss_wall_tjunction` pivots at its spine centre — the grid-natural T joint).
- **+Y up, +Z front, right-handed** — ✅ exporter bakes Rx(−90) from the authored Z-up mm frame.
- **Transforms applied** — ✅ zero `scale` keys on any node; rotations only as joint rest identity.
- **Triangle budget (§5)** — ✅ enforced by the gate; every piece under budget (worst: 324/350).
- **Flat shading, triangles only** — ✅ per-face normals, mode-4 triangles, no smoothing groups.
- **One material / 128×128 texture** — ⚠ deviation: repo-standard PBR material colours (see below).
- **`COL_` child, ≤32-tri hull** — ✅ in §6's own preferred form: `KHR_physics_rigid_bodies`
  colliders (Sand3D supports the extension). Every collider is an implicit box (12-tri) or a
  convex hull that triangulates ≤ 28 tris (octagon prisms); doorframes ship per-member colliders
  with the walkthrough core verified clear.
- **Tiles snap edge to edge, no seam** — ✅ proven: 2×2 floor tiles + 2 walls span exactly
  6000.000 × 6000.000 mm; render: `preview/s3d_seam_test.png`.
- **Validator** — ✅ official Khronos glTF-Validator: VALID, 0 errors × 181.

## Work-order detail notes — delivered

- **Jetpack:** twin octagonal thruster cans + nozzles, harness backplate with shoulder hooks and
  straps, teal glowing fuel gauge (collider-free). 324/350, dynamic, 18 kg.
- **Terminal:** flat 1000 × 600 mm emissive face named exactly `ScreenPlane`, facing glTF +Z.
- **Airlock hatch:** octagonal 1400 mm pressure door built as eight annular sectors alternating
  orange/crimson — the rim of hazard stripes; `hatch_hinge` swings it outward 0..90°. Door hull:
  octagon prism = 28 tris, inside §6's 32-tri budget.
- **Glass tube:** glass is its own material slot (opacity 0.28, collider-free); teal brace rings +
  slate end collars carry collision.
- **Pipes:** straight / elbow / tee share the exact octagonal 196 mm core with 200 mm flanges;
  ends align mm-for-mm, and every arm is its own collider (no hull spans a connector void).

## Deviations (deliberate, from the repo's Step-14 adaptation of this work order)

1. **`COL_` meshes → `KHR_physics_rigid_bodies` colliders.** Work Order §6 itself prefers the
   extension when Sand3D supports it — it does. Every collider is a 12-tri implicit box or a
   ≤ 28-tri octagon-prism hull: the §6 budget is met everywhere.
2. **Materials instead of a 128×128 PNG.** The repo's PS2/Dreamcast++ look is material-colour
   based (chalk #DCE2DD, slate #23282D, orange #D85A2A, teal #16A89B, crimson #B81D24); texture
   skins are banned by `prompts/step14-space-station-kit.md` §5. UVs box-projected, 1 uv = 1 m.
3. **Door height 2100 mm** (work order sketched 2200): the kit's locked walkthrough standard.
4. **STEP open/close animations + KHR_interactivity on the 2 jointed pieces**, and physics-linked
   multi-root scene graphs — the exporter's ratified Layer-A/Layer-B behaviour shared with all
   107 pre-existing pieces; rest pose is the closed pose.
5. ~~Triangle budgets~~ — **resolved this session**: `tri_budget` is a hard gate in
   `build_and_check.py`; the 14 initially-over-budget pieces were re-authored (stacked colour
   bands, separate flush parts, pre-grown chamfers, ≤ 2 pocket cuts) and now sit at 40–324 tris.

## Verify it yourself

```bash
.venv-sand3d/bin/python sand3d/build_and_check.py --only ss_floor_tile,ss_wall_door,ss_hatch_airlock
npx gltf-transform inspect delivery/day-001/ss_hatch_airlock.glb
npx gltf-validator delivery/day-001/ss_floor_tile_3x3.glb
```

Programs: `sand3d/programs/ss_*.py` · Queue: `sand3d/queue.json` · Manifest:
`out_sand3d/manifest.json` · Previews: `preview/s3d_ss_*.png` + `s3d_seam_test.png`.
