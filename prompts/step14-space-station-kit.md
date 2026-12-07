# Step 14 Master Plan — Space Station Modular Kit (26 Pieces, PS2 × Dreamcast++ / C12 Grid)

Pure Python + `sand3d` (`bpy 5.2` in `.venv-sand3d`) + `tools/anim.py`.

---

## 0. HARD CONSTANTS (LOCKED)

- **Module & Exact Envelope:** `3000 mm` (`3.000 m`) C12 module; standard walls/slabs `200 mm` thick; walkthrough doorway height `2100 mm`.
- **Authored Axes (`sand3d`, integer mm):** `+Z` up, floor bottom at `Z = 0`, `X` centered (`X in [-1500, +1500]`), **`-Y` is exterior/front** (`sand3d/export_khr.py` applies `Rx(-90)`: `(x, y, z) -> (x, z, -y) / 1000`, mapping `-Y` to glTF `+Z` front and `+Z` to glTF `+Y` up).
- **Floor Slabs:** Every piece rests with `Z_min == 0` (bottom-center origin `(0, 0, 0)` per `build_and_check.py`). Floor/deck slabs span `Z in [0, 200]`; ceiling tiles span `Z in [0, 200]` at local origin (placed at `+2800 mm` or `+3000 mm` in scene assembly).
- **Derived Constants (EXACT):** `1500 * sqrt(3) = 2598.076 mm` for C12 equilateral triangle tiles (`ss_floor_tri`, `ss_ceiling_tri`, edge `3000 mm`, bounding box `[3000, 2598, 200]`).
- **Co-planar / Boolean Rule:** Offset proud trim, hazard bands, louvers, and frames by `>= 2 mm`; any `s3d.cut()` boolean tool overshoots thickness by `>= 2 mm` on both sides (`>= 204 mm` for `200 mm` slabs) so every cut face stays crisp and outward-wound.
- **House Rules:** `at(z=...)` places base at `z`; after `s3d.join()`, place parts with `at(..., anchor="-X-Z")`; assign `s3d.material(...)` at part birth.
- **Acceptance Tolerances (Numeric):**
  - Authored `s3d.bbox`: `±0.5 mm` against `dims_mm`
  - World extents (from exported `.glb` bytes): `±0.05 mm`
  - Floor bottom: authored `|Z_min| <= 1e-6`, world `|Y_min| <= 1e-4 m`
  - Node transforms: scale `1,1,1` omitted; clean snake_case node names; Khronos `glTF-Validator` `numErrors == 0`; `PASS all N` exit `0`.

---

## 0.5 Coordinator Preflight (Run BEFORE Spawning Workers)

1. Leave all existing 106 green pieces in `sand3d/queue.json`, `sand3d/programs/`, `sand3d/export_khr.py`, and `sand3d/build_and_check.py` unmodified unless queue metadata support is needed.
2. Append the 26 Step-14 rows below to `sand3d/queue.json` using the exact schema:
   `{"id", "family", "out", "dims_mm", "joints", "mass_kg", "colliderMode", "doorframe", "socketType", "ok": false}`.

---

## 1. Pieces (ONE TABLE — 26 Space Station Pieces, 4 Families)

| id | out | family | dims_mm | joints | mass_kg | colliderMode | doorframe | socketType | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ss_floor_tile` | `ss_floor_tile_3x3.glb` | `station_structure` | `[3000, 3000, 200]` | `[]` | `{}` | `box` | `false` | `floor` | Chalk deck panels (`#DCE2DD`), slate chamfer seams (`#23282D`), orange edge notches (`#D85A2A`, `>= 2 mm`). |
| `ss_ceiling_tile` | `ss_ceiling_tile_3x3.glb` | `station_structure` | `[3000, 3000, 200]` | `[]` | `{}` | `box` | `false` | `ceiling` | Ribbed overhead bulkhead (`#DCE2DD` + `#23282D`), recessed cable trough, teal light strips (`#16A89B`, `emission=0.8`, `no_collider`). |
| `ss_floor_tri` | `ss_floor_tri_3m.glb` | `station_structure` | `[3000, 2598, 200]` | `[]` | `{}` | `convexHull` | `false` | `floor_tri` | C12 equilateral triangle deck (`1500*sqrt(3)` altitude), chamfered rim & orange corner tabs. |
| `ss_ceiling_tri` | `ss_ceiling_tri_3m.glb` | `station_structure` | `[3000, 2598, 200]` | `[]` | `{}` | `convexHull` | `false` | `ceiling_tri` | C12 equilateral triangle ceiling slab (`1500*sqrt(3)` altitude), center teal diffuser (`no_collider`). |
| `ss_wall_straight` | `ss_wall_straight_3x3.glb` | `station_structure` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | `Y in [-100, +100]`; chamfered hull ribs (`#DCE2DD`), slate plinth (`#23282D`), teal stripe (`#16A89B`). |
| `ss_wall_door` | `ss_wall_door_3x3.glb` | `station_structure` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `true` | `wall` | `1200x2100` walkthrough opening (`panel_left`/`panel_right`/`lintel`) framed in safety orange (`#D85A2A`). |
| `ss_wall_window` | `ss_wall_window_3x3.glb` | `station_structure` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | `1600x1200` `s3d.cut()` viewport at sill `900 mm`, chamfered mullion & clear pane (`opacity=0.28`, `no_collider`). |
| `ss_wall_corner` | `ss_wall_corner_3x3.glb` | `station_structure` | `[3000, 3000, 3000]` | `[]` | `{}` | `trimesh` | `false` | `wall_corner` | L-junction (`200 mm` walls along tile edges) with orange outer stanchion; `trimesh` keeps interior room open. |
| `ss_wall_tjunction` | `ss_wall_tjunction_3x3.glb` | `station_structure` | `[3000, 3000, 3000]` | `[]` | `{}` | `trimesh` | `false` | `wall_t` | T-junction (`200 mm` spine + center spur); `trimesh` preserves walkable alcove clearance. |
| `ss_hatch_airlock` | `ss_hatch_airlock.glb` | `station_structure` | `[1400, 300, 2400]` | `["hatch_hinge"]` | `{"hatch_hinge": 55.0}` | `box` | `true` | `door` | `900x2100` collar (`panel_left`/`panel_right`/`lintel`) + 18-gon `1400 mm` hatch leaf w/ crimson/orange rim (`#B81D24`). |
| `ss_pipe_straight` | `ss_pipe_straight_3m.glb` | `station_conduits` | `[3000, 200, 200]` | `[]` | `{}` | `box` | `false` | `conduit` | `3000 mm` octagonal `200 mm` OD pipe along X, exact `200 mm` end flanges at `X=±1500`, orange bands. |
| `ss_pipe_elbow` | `ss_pipe_elbow_1x1.glb` | `station_conduits` | `[1000, 1000, 200]` | `[]` | `{}` | `convexHull` | `false` | `conduit` | Chamfered 90-deg `200 mm` OD coolant bend with grid-aligned flanged sockets. |
| `ss_pipe_tee` | `ss_pipe_tee_1x1.glb` | `station_conduits` | `[1000, 1000, 200]` | `[]` | `{}` | `convexHull` | `false` | `conduit` | Three-way `200 mm` OD coolant T-manifold with matching bolted collars. |
| `ss_tube_glass` | `ss_tube_glass_3m.glb` | `station_conduits` | `[3000, 800, 800]` | `[]` | `{}` | `box` | `false` | `conduit` | Clear octagonal `800 mm` corridor tube (`opacity=0.28`), teal brace rings (`#16A89B`), slate end collars. |
| `ss_vent_grille` | `ss_vent_grille_1x1.glb` | `station_conduits` | `[1000, 200, 1000]` | `[]` | `{}` | `box` | `false` | `vent` | Duct housing + angled intake louvers (`no_collider` on joined louvers) & crimson latch (`#B81D24`). |
| `ss_crate_small` | `ss_crate_small_1m.glb` | `station_cargo` | `[1000, 1000, 1000]` | `[]` | `{}` | `box` | `false` | `prop` | Faceted `1000 mm` supply cube (`dynamic_root: True`), recessed handholds, orange corner bumpers. |
| `ss_crate_large` | `ss_crate_large_1.5m.glb` | `station_cargo` | `[1500, 1500, 1500]` | `[]` | `{}` | `box` | `false` | `prop` | Heavy `1500 mm` cargo cube (`dynamic_root: True`), X-brace ribs & teal stripe (`#16A89B`). |
| `ss_container_half` | `ss_container_half_3x1.5.glb` | `station_cargo` | `[3000, 1500, 1500]` | `[]` | `{}` | `box` | `false` | `prop` | Ribbed `3000 mm` logistics pod (`dynamic_root: True`), forklift slots, crimson warning band (`#B81D24`). |
| `ss_canister_fuel` | `ss_canister_fuel_1m.glb` | `station_cargo` | `[500, 500, 1000]` | `[]` | `{}` | `convexHull` | `false` | `prop` | Octagonal fuel drum (`dynamic_root: True`), valve guard ring, safety-orange collar (`#D85A2A`). |
| `ss_tank_oxygen` | `ss_tank_oxygen_1.2m.glb` | `station_cargo` | `[400, 400, 1200]` | `[]` | `{}` | `convexHull` | `false` | `prop` | Faceted O2 tank (`dynamic_root: True`), teal band (`#16A89B`), brass regulator valve (`no_collider`). |
| `ss_jetpack` | `ss_jetpack.glb` | `station_equipment` | `[500, 300, 700]` | `[]` | `{}` | `convexHull` | `false` | `prop` | Twin faceted nozzles, harness saddle (`dynamic_root: True`), stepped glowing fuel bar (`#16A89B`, `no_collider`). |
| `ss_console_terminal` | `ss_console_terminal.glb` | `station_equipment` | `[1400, 700, 1200]` | `[]` | `{}` | `box` | `false` | `console` | Slanted bridge console + keypad bay + flat `1000x600 mm` face named `ScreenPlane` facing `-Y` (`#16A89B`, `emission=0.9`, `no_collider`). |
| `ss_locker` | `ss_locker_2m.glb` | `station_equipment` | `[600, 500, 2000]` | `["locker_hinge"]` | `{"locker_hinge": 14.0}` | `box` | `false` | `prop` | Crew gear cabinet (`cabinet_body` static) + hinged vented door leaf (`locker_hinge`, `0..100 deg` outward toward `-Y`). |
| `ss_ladder` | `ss_ladder_3m.glb` | `station_equipment` | `[600, 100, 3000]` | `[]` | `{}` | `box` | `false` | `ladder` | Twin steel rails + 10 orange rungs (`#D85A2A`, `no_collider` on joined rungs; single box collider over frame). |
| `ss_light_fixture` | `ss_light_fixture.glb` | `station_equipment` | `[800, 200, 200]` | `[]` | `{}` | `box` | `false` | `fixture` | Chamfered slate shroud (`#23282D`) + cool-white emitter bar (`#E8F4FF`, `emission=1.2`, `no_collider`). |
| `ss_solar_panel` | `ss_solar_panel_3m.glb` | `station_equipment` | `[3000, 100, 1500]` | `[]` | `{}` | `box` | `false` | `panel` | Structural spine + twin indigo solar arrays (`#1E2B48`) with silver busbars (`no_collider` on joined busbars). |

---

## 2. Physics Joints Table

Open = pose value at range max. Revolute drive pinned `180.0 / 18.0`.

| piece_id | joint_name | kind | axis (sand3d) | range | anchor (`on=...`) | mass_kg | drive |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ss_hatch_airlock` | `hatch_hinge` | `revolute` | `Z` | `0..90 deg` | `s3d.bbox(panel_left, "+X-Z")` | `55.0` | `180.0 / 18.0` |
| `ss_locker` | `locker_hinge` | `revolute` | `Z` | `0..100 deg` | `s3d.bbox(cabinet_body, "-X-Y-Z")` | `14.0` | `180.0 / 18.0` |

---

## 3. Collider & Collision Semantics

- **Khronos Physics Standard:** `sand3d/export_khr.py` emits `KHR_implicit_shapes` + `KHR_physics_rigid_bodies` + joints + `KHR_interactivity` directly onto the visual mesh nodes.
- **Static Architecture (`box` / `convexHull` / `trimesh`):** `isKinematic: true`, `mass: 0`. Corner/T walls use `trimesh` so characters can walk inside the L/T recesses.
- **Movable Props (`station_cargo` + `ss_jetpack`):** Set `"dynamic_root": True` in `PIECE_META` exclusively on these free-standing movable props; architectural walls, floors, ceilings, and conduits stay static (`isKinematic: true`).
- **Doorframe Split (`doorframe: true`):** `ss_wall_door` and `ss_hatch_airlock` split static structure into `panel_left`, `panel_right`, and `lintel` (`n_colliders >= 3`, walkthrough core unobstructed).
- **Decorative Sub-parts (`no_collider`):** Thin glass panes, louvers, emissive strips, `ScreenPlane`, regulator valves, rungs, and solar busbars are joined cleanly per role and named in `PIECE_META["no_collider"]`.

---

## 4. Files & Ownership (EXPLICIT & COLD)

- **Coordinator ONLY:** Append Step-14 rows to `sand3d/queue.json`, verify full suite (`132/132` = `106 + 26`), render previews (`render_previews.py`), update `out_sand3d/manifest.json`, `ASSETS.md`, `README.md`, `git commit` & `git push`.
- **4 Specialist Family Workers (`station_structure`, `station_conduits`, `station_cargo`, `station_equipment`):**
  - **WRITE:** `sand3d/programs/<your ids>.py` ONLY (including `PIECE_META`).
  - **READ-ONLY:** `tools/**`, `sand3d/export_khr.py`, `sand3d/build_and_check.py`, `sand3d/queue.json`, `sand3d/render_previews.py`, `docs/**`, `prompts/**`, `README.md`, `ASSETS.md`. Coordinator owns all `git` operations.
- **Worker verification gate:**
  `.venv-sand3d/bin/python sand3d/build_and_check.py --only <id1>,<id2>,...`

---

## 5. Style Bar (Exemplar Reference)

- **EXEMPLARS:** `sand3d/programs/gate_portcullis.py`, `sand3d/programs/wall_obsidian_steel.py`, `sand3d/programs/prop_steel_barrel.py` — crisp PS2 / Dreamcast++ stylized orbital CAD: matte chalk-white hull (`#DCE2DD`, `roughness=0.9`), flat graphite frame (`#23282D`), bold safety-orange (`#D85A2A`), teal (`#16A89B`), and crimson (`#B81D24`) accents, crisp faceted chamfers, real `s3d.cut()` openings, `-Y` exterior front faces, floor base seated at `Z = 0`, and procedural PBR materials.

---

## 6. Done Means & Decision Rights

- **Worker done means:** `--only <your ids>` exits `0` with `PASS all N`, Khronos `glTF-Validator` `VALID` (`0` errors), and reply table reporting `<id>: PASS (nodes/colliders/pjoints/mass) + deviations`.
- **Coordinator done means:** Full suite (`132/132`) passes with `0` failures + Khronos `VALID`, previews rendered (`preview/s3d_*.png`), `out_sand3d/manifest.json`, `ASSETS.md`, and `README.md` updated, committed, and pushed.
- **Decision rights:** Coordinator decides tolerances, `queue.json` fields, and `PIECE_META` helpers; user approves changing Section 0 constants, dropping/renaming pieces, or altering collision filters.
