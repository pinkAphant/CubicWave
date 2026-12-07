# Step 16 Master Plan — C12 City Scene Assembly & Dreamcast++ Detail Pass (`tri_budget: 1500`)

Pure Python + `sand3d` (`bpy 5.2` in `.venv-sand3d`) + `tools/anim.py`.

---

## 0. MISSION & CONTEXT

1. **`sand3d/queue.json` `tri_budget` is now uncapped to `1500` triangles** across all 74 `station_*` pieces (previously starved at `120..350` triangles, which forced plain 48-tri boxes on `ss_room_*` and 8-gon prisms on `ss_hatch_airlock` / `ss_pipe_*`).
2. **Part 1 — C12 City Scene (`sand3d/programs/c12_scene_city.py` + `sand3d/build_city_scene.py`)**:
   - Compose the 107 C12 City & Building pieces (`R_*` $6\times 6\text{ m}$ roads, `S_*` 12-gon curbed sidewalks, `found_sq_3x3` / `found_tri_3m`, 32 Step-13 `shinobi_edo` / `dreamcast_tower` / `residential_skins` / `industrial_street` wall skins, and 35 `house_props` / `vice_pack` props) into a walkable city block scene: **`out_sand3d/c12_scene_city.glb`**.
3. **Part 2 — Dreamcast++ / PS2 Visual Upgrade on Low-Poly `station_*` Hulls**:
   - Upgrade the lowest-poly `station_rooms` and `station_structure` modules (`ss_room_open`, `ss_room_cell_*`, `ss_corridor_*`, `ss_wall_corner`, `ss_hatch_airlock`, `ss_pipe_*`) from `40–130` tris up to **`400–1,200` tris** (chamfered exterior hull ribs, recessed panel channels via `s3d.cut()`, 16-gon/18-gon faceted cylinders, orange/teal trim bands $\ge 2\text{ mm}$ proud) while keeping exact `dims_mm`, walkthrough openings, and box/per-arm colliders intact.

---

## 1. PART 1 — `sand3d/build_city_scene.py` & `out_sand3d/c12_scene_city.glb`

Create `sand3d/build_city_scene.py` modeled directly on `sand3d/build_scene.py`:
1. Load `sand3d/programs/c12_scene_city.py`, call `s3d.empty_scene()`, build `obj = m.build()`, seat `s3d.at(obj, z=0)`, and export to `out_sand3d/c12_scene_city.glb` via `export_khr.export_piece(obj, OUT, meta={"colliderMode": "box"})`.
2. Expand `c12_scene_city.py` if needed so it showcases:
   - **Road-First Network**: 4-way `road_intersect_6x6` at `(0, 0)` flanked by `road_crosswalk_6x6`, `road_straight_6x6`, `sidewalk_corner_r3` (12-gon cyclotomic corners), `sidewalk_ramp_3x6`, and `sidewalk_3x6`.
   - **4 Distinct Multi-Story / Walkable Corner Buildings**:
     - **NW — Shinobi Neo-Edo Teahouse & Shrine**: `wall_neon_shrine_gate`, `wall_shoji_sliding_door` (`shoji_slide_l`/`shoji_slide_r` joints live), `wall_shrine_lacquer`, `wall_shinobi_balcony`, `wall_curved_eave_parapet`.
     - **NE — Dreamcast Civic / Azure Curtain Tower**: `wall_marquee_lobby`, `wall_curtain_azure`, `wall_brutalist_ribbed`, `wall_tower_pilaster`, `wall_tower_ribbon_win`, connected to NW by an elevated **`wall_skywalk_glass` bridge** spanning across the north avenue at $z = 3400\text{ mm}$.
     - **SW — Streamline Moderne Chrome Diner & Arcade**: `wall_diner_chrome`, `wall_shopfront_open`, furnished with `prop_diner_booth`, `prop_arcade_cabinet`, `vice_jukebox_neon`, `prop_vending_soda`, `prop_vending_snack`.
     - **SE — Industrial Rollup Garage & Service Bay**: `wall_garage_rollup` (`shutter_raise` prismatic joint live), `wall_gas_station_bay`, `wall_corrugated_steel`, furnished with `prop_workbench_tier2`, `prop_tool_cupboard`, `prop_steel_barrel`, `vice_dumpster_hinged`.
   - **C12 Honeycomb Pavilion / Plaza Annex**: Include at least one `found_tri_3m` + `roof_tri_3m` equilateral-triangle C12 bay (`2598.076 mm` altitude) to prove C12 square + triangle closure in the city scene.
3. Verify `out_sand3d/c12_scene_city.glb`:
   - World floor `|Y_min| <= 1e-3 m`
   - Implicit unit scale `[1, 1, 1]` omitted on every node; clean snake_case node names matching program part identifiers
   - Physics joints (`shoji_slide_l`, `shoji_slide_r`, `shutter_raise`, etc.) exported with STEP animations
   - Official Khronos `glTF-Validator` reports `Verdict: VALID` (`0` errors)
   - Render preview `preview/s3d_scene_city.png` and write `delivery/city/SCENE_REPORT.md` + copy `delivery/city/c12_scene_city.glb`.

---

## 2. PART 2 — DREAMCAST++ VISUAL UPGRADE FOR `station_*` (`400–1,200` TRIS)

Now that `sand3d/queue.json` has `tri_budget: 1500` on every `station_*` piece:
1. Upgrade the external shell geometry on `ss_corridor_straight`, `ss_corridor_l`, `ss_corridor_t`, `ss_corridor_cross`, `ss_corridor_door`, `ss_corridor_window`, `ss_room_open`, `ss_room_cell_door`, `ss_room_cell_window`, and `ss_hatch_airlock`:
   - Add chamfered exterior structural ribs (`#23282D`), recessed hull panel pockets (`s3d.cut()` inset by `12–20 mm`), safety-orange (`#D85A2A`) and teal (`#16A89B`) trim bands ($\ge 2\text{ mm}$ proud, joined into `PIECE_META["no_collider"]` so collider count stays lean).
   - Upgrade `ss_hatch_airlock`, `ss_pipe_straight`, `ss_pipe_elbow`, `ss_pipe_tee`, `ss_canister_fuel`, and `ss_tank_oxygen` from 8-gon to **16-gon** faceted cylinders (keeping collider mode `box` / per-arm `convexHull`).
2. Re-run:
   ```bash
   .venv-sand3d/bin/python sand3d/build_and_check.py
   .venv-sand3d/bin/python sand3d/build_scene.py
   .venv-sand3d/bin/python sand3d/build_city_scene.py
   .venv-sand3d/bin/python sand3d/render_previews.py
   ```
3. Confirm `181/181` pieces + `ss_scene_decks.glb` + `c12_scene_city.glb` all pass with `0` errors and Khronos `VALID`, then commit and push.
