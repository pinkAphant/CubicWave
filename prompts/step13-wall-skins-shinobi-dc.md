# Step 13 Master Plan — 32 KHR Building Wall Skins (Shinobi PS2 × Dreamcast++ / NoFog Kit)

Visual references:
- `riff/shinobi_dc_1_wall_skins.png` (8-panel orthographic 3.0m wall skin catalog)
- `riff/shinobi_dc_2_nofog_vista.png` (NoFog Dreamcast++ × Shinobi PS2 sunlit street mockup)

Pure Python + `sand3d` (`bpy 5.2` in `.venv-sand3d`) + `tools/anim.py`.

---

## 0. HARD CONSTANTS (LOCKED)

- **Module & Exact Wall Envelope:** `3000 mm` (`3.000 m`) C12 edge. Structural core wall thickness = `200 mm` centered on `Y in [-100, +100]` so walls join flush on C12 square/triangle corners even when exterior relief projects toward `-Y`.
  - **LOCKED WALL BOUNDS:** Every Step-13 wall spans `X in [-1500, +1500]`, `Z in [0, 3000]`, and `Y in [100 - dims_mm[1], +100]` (interior face flush at `Y_max == +100 mm`, with all exterior relief and cantilever projecting strictly toward `-Y`).
- **Axes (authored in `sand3d`, integer mm):** `+Z` up, floor at `Z = 0`, `X` centered (`X in [-1500, +1500]`), **`-Y` is exterior front**. `sand3d/export_khr.py` applies `Rx(-90)`: `(x, y, z) -> (x, z, -y) / 1000`, mapping `-Y` to glTF `+Z` front and `+Z` to glTF `+Y` up. Place all exterior facade detail on the `-Y` face.
- **Door & walkthrough openings (sill at `Z = 0`):**
  - Single door opening: `900 × 2100 mm` (`X in [-450, +450]`, `Z in [0, 2100]`)
  - Double / shrine / lobby opening: `1800 × 2100 mm` (`X in [-900, +900]`, `Z in [0, 2100]`)
  - Wide vehicle / open shopfront opening: `2400 × 2100 mm` (`X in [-1200, +1200]`, `Z in [0, 2100]`)
- **Derived constants (EXACT):** `1500 * sqrt(3) = 2598.076 mm`.
- **Co-planar / boolean rule:** Step every proud trim, neon strip, clapboard, fin, or mullion `>= 2 mm` proud or recessed from adjacent faces (`facade_deco`'s `160 mm` wall pattern). Overshoot every `s3d.cut` tool past wall thickness by `>= 2 mm` on both sides (`>= 204 mm` for a `200 mm` wall) so every cut face stays clean and outward-wound.
- **Acceptance tolerances (numeric):**
  - Authored dims (`s3d.bbox`): `±0.5 mm` against `dims_mm`
  - World dims (from shipped `.glb` bytes with node TRS applied): `±0.05 mm` (checker currently enforces `±0.01 mm`)
  - Floor: authored `|Z| <= 1e-6`, world `|Y| <= 1e-4 m`
  - Implicit unit scale `[1, 1, 1]` omitted on every node; clean snake_case node names matching program part identifiers
  - Khronos `glTF-Validator` `numErrors == 0` (`VALID`)
  - `PASS all N` exit code `0` required for both `--only` and full suite.

---

## 0.5 Coordinator Preflight (Step 13.0 — Run BEFORE Spawning Workers)

1. **Outside-edit protocol (Standing Rule #11):**
   Diff all currently uncommitted edits (`sand3d/export_khr.py`, `sand3d/build_and_check.py`, `sand3d/programs/prop_steel_barrel.py`, `sand3d/programs/road_*.py`, `out_sand3d/*`, `out/validation_report.txt`, `prompts/prompt-contract.md`), re-run `.venv-sand3d/bin/python sand3d/build_and_check.py` (must report `PASS all 74` + Khronos `VALID`), and commit with the source named:
   `reconcile: Gemini exporter pass (compound props, trimesh/convexHull, no_collider) + prompt-contract`
2. **Data-driven `colliderMode` + `doorframe` in `export_khr.py` & `build_and_check.py` (Prompt Contract Item #3):**
   - Pass queue fields `colliderMode` (`"box" | "convexHull" | "trimesh" | "none"`) and `doorframe` (`bool`) into `export_piece(..., meta=...)` / `check_piece(...)` so `export_khr.py` reads `colliderMode` from data instead of hardcoding new filenames in `CONVEX_OUTPUTS` / `TRIMESH_OUTPUTS` (keep backwards compatibility for the Step-9 21 pieces).
   - Update `DOORFRAME_PIECES` check in `sand3d/build_and_check.py` so any piece with `"doorframe": true` in `queue.json` is verified automatically: require `n_colliders >= 3`, and fail only if a collider box blocks the walkthrough opening (`s["box"]["size"][0] > 2.0 and s["box"]["size"][1] > 1.5`), so valid `2400 × 900 mm` wide lintels above `Z = 2100 mm` (`wall_garage_rollup`, `wall_shopfront_open`) pass cleanly.
3. **Populate `sand3d/queue.json`:**
   Append all 32 Step-13 rows with exact schema:
   `{"id", "family", "out", "dims_mm", "joints", "mass_kg", "colliderMode", "doorframe", "socketType", "ok": false}`
   before launching the 4 specialist family workers.

---

## 1. Pieces (ONE TABLE — 32 Building Wall Skins, 4 Families × 8 Pieces)

Exact queue schema per row: `{"id", "family", "out", "dims_mm", "joints", "mass_kg", "colliderMode", "doorframe", "socketType", "ok": false}`.

| id | out | family | dims_mm | joints | mass_kg | colliderMode | doorframe | socketType | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `wall_shoji_lattice` | `wall_shoji_lattice_3x3.glb` | `shinobi_edo` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Dark hinoki frame (`#2b221e`), backlit shoji screen (`#ffe7b3`, `emission=0.8`), `no_collider` on inner kumiko lattice sticks. |
| `wall_shoji_sliding_door` | `wall_shoji_sliding_door_3x3.glb` | `shinobi_edo` | `[3000, 260, 3000]` | `["shoji_slide_l", "shoji_slide_r"]` | `{"shoji_slide_l": 16.0, "shoji_slide_r": 16.0}` | `box` | `true` | `wall` | `1800×2100` walkthrough opening (`panel_left`/`panel_right`/`lintel` at `Y in [-100,+100]`); track trim + 2 sliding shoji leaves at `Y in [-160,-104]` sliding outward `560 mm` cleanly in front of side panels with full clearance. |
| `wall_shrine_lacquer` | `wall_shrine_lacquer_3x3.glb` | `shinobi_edo` | `[3000, 260, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Vermilion lacquered end pillars (`#b81d24`, `260 mm`), chalk plaster core (`#f0efe8`, `200 mm`), obsidian plinth + stepped bracket cornice. |
| `wall_obsidian_steel` | `wall_obsidian_steel_3x3.glb` | `shinobi_edo` | `[3000, 220, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Shinobi PS2 chamfered obsidian titanium plates (`#1d232b`), recessed vermilion energy trim (`#ff2233`, `emission=1.2`, `no_collider`), vertical bolted channels. |
| `wall_ceramic_subway` | `wall_ceramic_subway_3x3.glb` | `shinobi_edo` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Gloss white ceramic tile panels (`#f4f6f8`), Sega-azure horizontal transit stripe (`#008cff`), brushed stainless kickplate & chamfered top rail. |
| `wall_shinobi_balcony` | `wall_shinobi_balcony_3x3.glb` | `shinobi_edo` | `[3000, 700, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | `200 mm` obsidian concrete wall with `cut` window recess + cantilevered `500 mm` (`-Y`) steel balcony deck & cyan safety-glass parapet (`no_collider` on thin handrail bars). |
| `wall_curved_eave_parapet` | `wall_curved_eave_parapet_3x3.glb` | `shinobi_edo` | `[3000, 600, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Top-floor Neo-Edo parapet wall with stepped upswept dark-slate eaves (`400 mm` `-Y` overhang) + warm amber under-eave lantern strip (`emission=1.0`, `no_collider`). |
| `wall_neon_shrine_gate` | `wall_neon_shrine_gate_3x3.glb` | `shinobi_edo` | `[3000, 300, 3000]` | `[]` | `{}` | `box` | `true` | `wall` | `1800×2100` walkthrough Neo-Torii portal (`panel_left`/`panel_right`/`lintel`) with crimson chamfered columns, stepped double beam, glowing cyan plaque (`emission=1.2`, `no_collider`). |
| `wall_curtain_azure` | `wall_curtain_azure_3x3.glb` | `dreamcast_tower` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Dreamcast sky-blue reflective curtain wall (`#24a0ed` glass + brushed aluminum mullion grid + dark spandrel band). |
| `wall_brutalist_ribbed` | `wall_brutalist_ribbed_3x3.glb` | `dreamcast_tower` | `[3000, 260, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Warm sunlit architectural concrete (`#d9d4c8`) with 6 proud chamfered vertical fins (`60 mm` `-Y` relief) for razor-sharp NoFog shadow reads. |
| `wall_tower_ribbon_win` | `wall_tower_ribbon_win_3x3.glb` | `dreamcast_tower` | `[3000, 220, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Continuous horizontal office ribbon window (`1200 mm` tall glazed band) with aluminum brow sunshade (`20 mm` proud `-Y`). |
| `wall_tower_pilaster` | `wall_tower_pilaster_3x3.glb` | `dreamcast_tower` | `[3000, 280, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Dreamcast/Deco limestone civic tower bay with twin fluted corner pilasters (`280 mm`), recessed bronze spandrel, tall center window. |
| `wall_skywalk_glass` | `wall_skywalk_glass_3x3.glb` | `dreamcast_tower` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Elevated skywalk enclosure: steel truss frame, full-height crystal-cyan glass bay, brushed handrail, glowing cyan floor guide strip (`emission=0.9`, `no_collider`). |
| `wall_civic_brick_red` | `wall_civic_brick_red_3x3.glb` | `dreamcast_tower` | `[3000, 220, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Warm terracotta/civic red brick courses (chamfered stepped reliefs, `#a84438`), limestone base plinth & top coping. |
| `wall_hospital_clean` | `wall_hospital_clean_3x3.glb` | `dreamcast_tower` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Clean white composite cladding panels (`#f4f6f9`) with recessed chamfer seams, crisp teal civic stripe (`#16a89b`), stainless corner guards. |
| `wall_marquee_lobby` | `wall_marquee_lobby_3x3.glb` | `dreamcast_tower` | `[3000, 700, 3000]` | `[]` | `{}` | `box` | `true` | `wall` | `1800×2100` walkthrough cinema/arcade lobby (`panel_left`/`panel_right`/`lintel`) + cantilevered `500 mm` `-Y` lit marquee canopy (`emission=1.2`) and chrome speedlines (`no_collider` on trim strips). |
| `wall_clapboard_cream` | `wall_clapboard_cream_3x3.glb` | `residential_skins` | `[3000, 220, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Crisp stepped horizontal cream clapboard siding (12 overlapping boards, `20 mm` `-Y` proud, `#f4ebd9`), white corner boards, stone plinth. |
| `wall_clapboard_window` | `wall_clapboard_window_3x3.glb` | `residential_skins` | `[3000, 240, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Clapboard wall with `cut` `1200×1200` window recess at sill `900 mm`, projecting sill, twin beveled shutters (`no_collider`), sky-tinted glass pane. |
| `wall_clapboard_doorframe` | `wall_clapboard_doorframe_3x3.glb` | `residential_skins` | `[3000, 240, 3000]` | `[]` | `{}` | `box` | `true` | `wall` | Clapboard exterior entrance with `900×2100` walkthrough opening (`panel_left`/`panel_right`/`lintel`), molded trim, glowing porch sconce (`emission=0.9`, `no_collider`). |
| `wall_stucco_pastel` | `wall_stucco_pastel_3x3.glb` | `residential_skins` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Sunlit warm-peach/sand stucco wall (`#f5dcc0`) with crisp terracotta dado trim band, base plinth, and chamfered top coping. |
| `wall_barn_board_red` | `wall_barn_board_red_3x3.glb` | `residential_skins` | `[3000, 220, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Bold ranch-red vertical board-and-batten timber siding (`#b3362e`) with proud white trim rails & corner battens. |
| `wall_interior_wainscot` | `wall_interior_wainscot_3x3.glb` | `residential_skins` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Residential interior wall: clean cream plaster upper, chamfered chair rail at `900 mm`, recessed wainscoting panels, baseboard. |
| `wall_interior_doorframe` | `wall_interior_doorframe_3x3.glb` | `residential_skins` | `[3000, 200, 3000]` | `["leaf_hinge"]` | `{"leaf_hinge": 24.0}` | `box` | `true` | `wall` | Matching wainscoted `900×2100` interior doorway (`panel_left`/`panel_right`/`lintel`) + hinged paneled wood door leaf. |
| `wall_breeze_block` | `wall_breeze_block_3x3.glb` | `residential_skins` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Mid-century coastal perforated concrete breeze-block screen: `900 mm` solid dado + `cut` `2 rows × 5 cols` diamond/octagonal apertures above (`>= 40 mm` web, boolean tool `>= 204 mm` deep). |
| `wall_corrugated_steel` | `wall_corrugated_steel_3x3.glb` | `industrial_street` | `[3000, 220, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Ribbed galvanized factory steel cladding (`20 mm` `-Y` ribs), dark steel H-beam end columns, yellow/black hazard kickplate. |
| `wall_garage_rollup` | `wall_garage_rollup_3x3.glb` | `industrial_street` | `[3000, 240, 3000]` | `["shutter_raise"]` | `{"shutter_raise": 48.0}` | `box` | `true` | `wall` | `2400×2100` vehicle bay (`panel_left`/`panel_right`, `lintel` strictly `Z in [2100,3000]`) + rigid corrugated shutter (`2380×40×2100` at `Y in [-90,-50]`) rising `+2000 mm` on `+Z` like `gate_portcullis`. |
| `wall_diner_chrome` | `wall_diner_chrome_3x3.glb` | `industrial_street` | `[3000, 240, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Streamline Moderne chrome-and-turquoise diner facade with fluted steel lower dado, panoramic window band, pink/cyan neon strip (`emission=1.2`, `no_collider`). |
| `wall_shopfront_open` | `wall_shopfront_open_3x3.glb` | `industrial_street` | `[3000, 300, 3000]` | `[]` | `{}` | `box` | `true` | `wall` | Walkable `2400×2100` open bodega/arcade storefront (`panel_left`/`panel_right`/`lintel`), crisp tiled piers, recessed transom, header sign box (`no_collider` on sign trim). |
| `wall_alley_service` | `wall_alley_service_3x3.glb` | `industrial_street` | `[3000, 300, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Tokyo back-alley poured concrete (`200 mm` core) with `cut` louvered exhaust vent, vertical conduit pipes & breaker box (`100 mm` `-Y` proud, `no_collider` on pipes/louvers). |
| `wall_chainlink_security` | `wall_chainlink_security_3x3.glb` | `industrial_street` | `[3000, 200, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Perimeter security fence bay: `400 mm` concrete jersey base, steel posts/rails + semi-transparent perimeter collider `fence_panel` (`opacity=0.22`) blocking character traversal cleanly; thin diagonal cross-bars in `no_collider`. |
| `wall_gas_station_bay` | `wall_gas_station_bay_3x3.glb` | `industrial_street` | `[3000, 220, 3000]` | `[]` | `{}` | `box` | `false` | `wall` | Gloss white porcelain-enamel service-station wall with bold retro crimson/cobalt racing stripes and recessed service window. |
| `wall_glass_partition_door` | `wall_glass_partition_door_3x3.glb` | `industrial_street` | `[3000, 200, 3000]` | `["leaf_hinge"]` | `{"leaf_hinge": 28.0}` | `box` | `true` | `wall` | Brushed aluminum + crystal-glass office/showroom partition with `900×2100` walkthrough frame (`panel_left`/`panel_right`/`lintel`) + hinged glass door. |

---

## 2. Physics Joints Table

Open = pose value at range max. Revolute drive pinned `180.0 / 18.0`; prismatic drive mass-derived (`k = max(180.0, mass * 9.81 / 0.05)`, `c = 0.6 * 2 * sqrt(k * max(mass, 1))`).

| piece_id | joint_name | kind | axis (sand3d) | range | anchor (`on=...`) | mass_kg | drive |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `wall_shoji_sliding_door` | `shoji_slide_l` | `prismatic` | `-X` | `0..560 mm` | `s3d.bbox(panel_left, "+X-Z")` | `16.0` | mass-derived |
| `wall_shoji_sliding_door` | `shoji_slide_r` | `prismatic` | `X` | `0..560 mm` | `s3d.bbox(panel_right, "-X-Z")` | `16.0` | mass-derived |
| `wall_interior_doorframe` | `leaf_hinge` | `revolute` | `Z` | `0..90 deg` | `s3d.bbox(panel_left, "+X-Z")` | `24.0` | `180.0 / 18.0` |
| `wall_garage_rollup` | `shutter_raise` | `prismatic` | `Z` | `0..2000 mm` | `s3d.bbox(lintel, "-Z")` | `48.0` | mass-derived |
| `wall_glass_partition_door` | `leaf_hinge` | `revolute` | `Z` | `0..90 deg` | `s3d.bbox(panel_left, "+X-Z")` | `28.0` | `180.0 / 18.0` |

---

## 3. Collider & Collision Semantics

- **Static wall members (`colliderMode: "box"`):** `isKinematic: true`, `mass: 0`, `collisionFilter` omitted (runtime wants characters, vehicles, and props to collide cleanly against walls).
- **Moving leaves & shutters:** `convexHull: true` (automatic for moving bodies in `export_khr.py`), dynamic with spec `mass_kg`, `enableCollision: false` on joint.
- **Decorative thin elements (`no_collider`):** List emissive neon strips, inner kumiko lattice mullions, decorative shutters, conduit pipes, vent louvers, sign trim, handrail rods, and chainlink cross-bars by exact node name in `PIECE_META["no_collider"]` so they stay visual-only and carry `roles` / `buildingRole` cleanly with lean colliders.
- **Walkthrough doorways (`doorframe: true`):** Split static structure into separate `panel_left`, `panel_right`, and `lintel` static nodes (`n_colliders >= 3`) keeping the walkthrough core (`X in [-0.35, +0.35]`, `Y_gl in [0.10, 1.90]`) completely open.
- **One joint per body, anchors on named statics:** `s3d.joint(name, child, on=s3d.bbox(<static part>, "..."))`. Runner enforces one joint per moving body. Swinging `leaf_hinge` (`axis="Z"`, `range=(0, 90)`) swings inward toward `+Y` (away from `-Y` front); after `s3d.join()`, position joined doors via `s3d.at(door, x=..., anchor="-X-Z")`.
- **Multi-material moving leaves:** `export_khr.py` emits multi-primitive glTF meshes per distinct child material on moving bodies; always tag every part with `s3d.material(...)` at part birth.
- **Standalone / static node extras:** Keep walls static (`isKinematic: true`); root `s3d.assembly("<piece_id>", ...)` starts with `wall_`. Join repeated decorative sticks before naming them in `PIECE_META["no_collider"]`. `socketType: "wall"` stays recorded in `sand3d/queue.json` and manifest.

---

## 4. Files & Ownership (EXPLICIT & COLD)

- **Coordinator ONLY:**
  - Step 13.0 preflight (`sand3d/export_khr.py`, `sand3d/build_and_check.py`, `sand3d/queue.json`, Rule #11 reconcile commit)
  - Full-suite verification, preview renders (`sand3d/render_previews.py`), `out_sand3d/manifest.json`, `ASSETS.md`, `README.md`, `git commit` & `git push`.
- **4 Specialist Swarm Workers (`shinobi_edo`, `dreamcast_tower`, `residential_skins`, `industrial_street`):**
  - **WRITE:** `sand3d/programs/<your 8 ids>.py` ONLY (plus `PIECE_META` inside those files).
  - **READ-ONLY:** `tools/**`, `sand3d/export_khr.py`, `sand3d/build_and_check.py`, `sand3d/queue.json`, `sand3d/render_previews.py`, `README.md`, `docs/**`, `prompts/**`, `ASSETS.md`, and other families' programs. Coordinator owns all `git` operations.
- **Worker verification gate:**
  `.venv-sand3d/bin/python sand3d/build_and_check.py --only <id1>,<id2>,...,<id8>`

---

## 5. Style Bar (Exemplar Reference)

- **EXEMPLARS:** `riff/shinobi_dc_1_wall_skins.png`, `riff/shinobi_dc_2_nofog_vista.png`, `sand3d/programs/window_sash.py`, `sand3d/programs/door_hinged_double.py`, `sand3d/programs/gate_portcullis.py` — late-Dreamcast / early-PS2 Shinobi high-clarity stylized CAD: crisp chamfers, real `cut`/`shell` recesses, vibrant color-blocked materials, razor-sharp silhouette reads in clear sunlit air, `>= 2 mm` stepped trim planes, static wall kinematics, and `-Y` exterior facades.

---

## 6. Done Means & Decision Rights

- **Worker done means:** `--only <your 8 ids>` exits `0` with `PASS all 8`, Khronos validator `VALID` on all 8 `.glb` files, and reply table reporting `<id>: PASS (nodes/colliders/pjoints/mass) + deviations`.
- **Coordinator done means:** Full suite (`106/106`: 74 existing + 32 Step-13) passes `0` failures + Khronos `VALID`, showcase previews rendered (`preview/s3d_*.png`), `out_sand3d/manifest.json` + `ASSETS.md` + `README.md` updated, deviations documented honestly, committed and pushed.
- **Decision rights:**
  - *Coordinator decides alone:* tolerances, `queue.json` schema additions (`colliderMode`/`doorframe`), `PIECE_META` contract helpers, checker strengthening.
  - *Needs the user:* changing Section 0 constants, dropping or renaming a piece, changing collision semantics (`SelfAssembly` filter on/off), engaging upstream.
