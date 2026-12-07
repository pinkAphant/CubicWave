# Step 9–12 Master Plan — `export_khr.py`, Rust-Grade 3.0m C12 Kit, Furnished Interiors & Vice City Pack

This document is the authoritative specification for Steps 9–12 of `CubicWave`.
Pure Python + `sand3d` (`bpy 5.2` in `.venv-sand3d`) + `tools/kitlib.py` / `tools/anim.py`.

---

## 0. HARD CONSTANTS (LOCKED)

1. **PRESERVE `sand3d/programs/*.py` MILLIMETRE UNITS:** Every `sand3d` program stays authored in **exact integer millimetres** (`3000`, `2100`, `900`, `200`), Z-up, floor at `Z = 0`. `sand3d/export_khr.py` (~80 lines) multiplies coordinates by `0.001` when packing `.glb` buffers via `tools/anim.py:TaggedGltf`. All **21 existing `sand3d/programs/*.py` files remain untouched** in Step 9.
2. **C12 Module (`3.000 m` = `3000 mm`):**
   - Every foundation/floor/wall edge on the Rust-style C12 honeycomb lattice (`30°` increments, `Z[1/2, sqrt(3)]`, squares + `60°` equilateral triangles) is **`3.000 m` (`3000 mm`)**.
3. **Standard Wall Thickness = `0.200 m` (`200 mm`, 20 cm):**
   - Centered on the `3.000 m` foundation seam (`Z in [-0.100 m, +0.100 m]`), matching `wall_solid_3x3x200mm.glb` and `frame_single_900x2100.glb`. Flipping a wall `180°` (interior/exterior face) keeps its centerline on the exact seam.
4. **Standard Door Height = `2.100 m` (`2100 mm`):**
   - Single door opening: **`900 × 2100 mm`** (`0.900 × 2.100 m`), sill at `Y = 0.000 m`.
   - Double door opening: **`1800 × 2100 mm`** (`1.800 × 2.100 m`), sill at `Y = 0.000 m`.

---

## 1. STEP 9 — Replace `s3d.export()` with `sand3d/export_khr.py`

### 1.1 Exact Root Causes Verified in `out_sand3d/door_hinged_single_900x2100.glb`
Inspecting the shipped JSON chunk of `out_sand3d/door_hinged_single_900x2100.glb` proves four defects inside `s3d.export()` (`urdf.glb_tree`):
1. **Float32 scale drift on root node:** `"scale": [0.0010000000474974513, 0.0010000000474974513, 0.0010000000474974513]`. Physics engines (`KHR_implicit_shapes` / Rapier) require identity node scale `[1, 1, 1]` with vertex coordinates in true SI metres.
2. **Accumulated `bpy.data` name suffixes:** `lintel.002`, `panel_left.002`, `panel_right.002` leak across loop iterations in `build_and_check.py`.
3. **Double Z-up -> Y-up rotation on jointed subtrees:** `bpy`'s glTF exporter swaps mesh vertices to `+Y`-up, and `urdf.glb_tree` ALSO writes `"rotation": [0.5, 0.5, -0.5, 0.5]` on `leaf_hinge` plus `"rotation": [-0.5, -0.5, 0.5, 0.5]` on child `plank`, pitching leaves `-2.100 m` below `Y = 0` (`door_hinged_single`, `door_hinged_double`, `gate_arch`, `window_casement`, `facade_shopfront`).
4. **Missing KHR extensions:** `s3d.export()` only writes custom `extras.s3d_joint` — dropping `TaggedGltf`'s `KHR_interactivity` toggle AND omitting `KHR_implicit_shapes` + `KHR_physics_rigid_bodies`.

### 1.2 Exact Exporter Contract (`sand3d/export_khr.py`)
Write `sand3d/export_khr.py` on top of `tools/anim.py:TaggedGltf`:
1. **Clean `bpy` state before each `build()`:** purge orphan meshes/objects/materials so node names match program part names (`lintel`, `panel_left`, `leaf_hinge`) cleanly.
2. **Coordinate bake (`mm` Z-up -> `m` `+Y`-up, `+Z` front):**
   - Convert authored `(x_mm, y_mm, z_mm)` into SI metres (`+Y` up, `Y = 0` floor, `X` centred, `+Z` outward front; preserve winding so flat triangle normals point outward with `|n| = 1.0 ± 1e-4`).
   - Planar UVs: `1.0 UV unit = 1.000 m` where UVs are not already present.
   - **Implicit unit `[1, 1, 1]` scale omitted on every node.**
   - **Moving parts (`s3d.joint`):** rebase the moving mesh's vertices around its joint pivot `(px_m, py_m, pz_m)` and set the moving node's `translation` to `[px_m, py_m, pz_m]` relative to its parent static frame node, with rest `rotation` omitted (`[0, 0, 0, 1]`).
3. **Dual KHR Layer (`extensionsUsed` exclusively):**
   - **Layer A — Viewer Interactivity (already proven in `tools/anim.py`):**
     `KHR_node_hoverability`, `KHR_node_selectability`, `STEP` open/close animations, and `KHR_interactivity` two-state boolean select-toggle.
   - **Layer B — Rigid-Body Physics (`KHR_implicit_shapes` + `KHR_physics_rigid_bodies`):**
     - `extensions.KHR_implicit_shapes.shapes`: one `box` (`{"type": "box", "box": {"size": [sx, sy, sz]}}`, each dimension clamped `>= 0.04` m so `4 mm` paper tiles still get a `40 mm` non-tunneling collider) or `cylinder` per static part and per moving part.
     - `extensions.KHR_physics_rigid_bodies`:
       ```json
       {
         "physicsMaterials": [
           { "name": "KitSurface", "staticFriction": 0.6, "dynamicFriction": 0.5, "restitution": 0.1 }
         ],
         "collisionFilters": [
           { "name": "SelfAssembly", "collisionSystems": ["kit_piece"], "notCollideWithSystems": ["kit_piece"] }
         ],
         "physicsJoints": [
           {
             "limits": [
               { "linearAxes": [0, 1, 2], "min": 0, "max": 0 },
               { "angularAxes": [0, 2], "min": 0, "max": 0 },
               { "angularAxes": [1], "min": 0.0, "max": 1.5707963 }
             ],
             "drives": [
               { "type": "angular", "mode": "force", "axis": 1, "positionTarget": 0.0, "velocityTarget": 0.0, "stiffness": 180.0, "damping": 18.0 }
             ]
           }
         ]
       }
       ```
       *(For prismatic joints like `gate_raise` / `sash_slide` / drawers, lock `angularAxes: [0, 1, 2]` and the 2 fixed linear axes, unlock the 1 slide axis with `min`/`max` in **SI metres**, and set `drives[0].type = "linear"`).*
     - **Static architectural nodes:** `"extras": { "buildingRole": "<role>" }`, `"extensions": { "KHR_physics_rigid_bodies": { "motion": { "isKinematic": true, "mass": 0 }, "collider": { "geometry": { "shape": s_idx }, "physicsMaterial": 0, "collisionFilter": 0 } } }`.
     - **Moving leaf/sash/gate/drawer nodes:** `"extras": { "buildingRole": "<role>" }`, `"extensions": { "KHR_physics_rigid_bodies": { "motion": { "isKinematic": false, "mass": mass_kg, "centerOfMass": [cx, cy, cz] }, "collider": { "geometry": { "shape": s_idx }, "physicsMaterial": 0, "collisionFilter": 0 }, "joint": { "joint": j_idx, "connectedNode": parent_static_idx, "enableCollision": false } } }`.
     - **Standalone Toolgun-manipulable props (crates, chairs, barrels, arcade cabinets, etc.):** root node carries `isKinematic: false` with realistic SI `mass` (kg) so the runtime can spawn it `fixedRoot` inside a furnished building OR free-dynamic when grabbed/welded/thrustered by a Toolgun!

### 1.3 Step 9 Gate (`sand3d/build_and_check.py`)
Update `sand3d/build_and_check.py` to call `export_khr.export_piece(...)` and assert:
- **21/21** `authored_extents_mm` exact AND `world_extents_m` exact (`0` `ok: false` entries).
- World floor `Y = 0.000 ± 1e-4 m` on every piece; implicit `[1, 1, 1]` scale omitted; clean snake_case node names.
- Doorframes (`frame_single`, `frame_double`, `door_hinged_*`) emit **per-member box colliders** (`panel_left`, `panel_right`, `lintel`) leaving the `900 × 2100 mm` and `1800 × 2100 mm` doorway openings unobstructed.
- Official Khronos `glTF-Validator` reports `0` errors across `out_sand3d/*.glb` (`numErrors == 0`).
- Re-render `preview/s3d_*.png`, commit, and push **before** starting Step 10.

---

## 2. STEP 10 — Rust-Grade `3.000 m` C12 Structural & Street Kit

Every C12 structural piece uses the **`3000 mm` (`3.000 m`) edge**, **`200 mm` (`0.200 m`) wall/slab thickness**, and **`2100 mm` (`2.100 m`) door height**, enabling exact `30°` C12 square + equilateral-triangle honeycomb snapping (`Z[1/2, sqrt(3)]`, flush edge-to-edge seams):

### 2.1 C12 Foundations, Floors, Roofs & Stairs
| Module (`sand3d/programs/`) | Output `.glb` | Authored `X × Y × Z` (mm, Z-up) | Notes & Colliders |
| --- | --- | --- | --- |
| `found_sq_3x3` | `foundation_square_3x3.glb` | `3000 × 3000 × 200` | Horizontal square foundation deck (`4 × 3000 mm` C12 snap edges) |
| `found_tri_3m` | `foundation_triangle_3m.glb` | `3000 × 2598 × 200` | **Horizontal** equilateral triangle foundation (`3 × 3000 mm` C12 honeycomb edges, `h = 1500 * sqrt(3) = 2598.076 mm`) |
| `floor_sq_3x3` | `floor_square_3x3.glb` | `3000 × 3000 × 200` | Upper-story square floor/ceiling deck |
| `floor_tri_3m` | `floor_triangle_3m.glb` | `3000 × 2598 × 200` | Upper-story equilateral triangle floor/ceiling deck |
| `floor_frame_hatch` | `floor_hatch_3x3.glb` | `3000 × 3000 × 200` | Rust-style ladder/stair hatch frame (`cut` opening + hinged trapdoor leaf!) |
| `half_wall_3x1500` | `wall_half_3x1500x200mm.glb` | `3000 × 200 × 1500` | Rust-style `1.500 m` half-height wall / railing / jump-up shelf (`200 mm` thick) |
| `low_wall_3x900` | `wall_low_3x900x200mm.glb` | `3000 × 200 × 900` | Rust-style `0.900 m` balcony / parapet / shooting wall (`200 mm` thick) |
| `stairs_l_3x3` | `stairs_3x3.glb` | `3000 × 3000 × 3000` | `3.000 m` rise across `3.000 m` bay (15 treads × `200 mm` rise, compound tread colliders) |
| `roof_flat_3x3` | `roof_flat_3x3.glb` | `3000 × 3000 × 300` | Vice City flat stucco roof + `100 mm` parapet lip |
| `roof_gable_3x3` | `roof_gable_3x3.glb` | `3000 × 3000 × 1500` | Pitched `3.000 m` roof (`1500 mm` rise) |
| `roof_tri_3m` | `roof_triangle_3m.glb` | `3000 × 2598 × 1500` | Pitched roof cap over `found_tri_3m` honeycomb bays |
| `roof_ridge_3m` | `roof_ridge_3m.glb` | `3000 × 400 × 300` | Ridge cap |

### 2.2 Street & Sidewalk Tiles (`6000 mm` streets + `3000 mm` `150 mm`-curbed sidewalks)
| Module | Output `.glb` | Authored `X × Y × Z` (mm) | Details |
| --- | --- | --- | --- |
| `road_straight_6x6` | `R_Straight_6x6.glb` | `6000 × 6000 × 100` | Crowned asphalt + dashed center lane strip |
| `road_crosswalk_6x6` | `R_Crosswalk_6x6.glb` | `6000 × 6000 × 100` | White zebra crosswalk bars |
| `road_intersect_6x6` | `R_Intersection_6x6.glb` | `6000 × 6000 × 100` | 4-way stop lines + manhole detail |
| `sidewalk_3x6` | `S_Straight_3x6.glb` | `3000 × 6000 × 150` | `150 mm` concrete curb + scored `1500 mm` flags |
| `sidewalk_ramp_3x6` | `S_AccessibleRamp_3x6.glb` | `3000 × 6000 × 150` | `cut` accessible curb ramp for crosswalks & driveways |
| `sidewalk_corner_r3` | `S_Corner_12gon_R3.glb` | `3000 × 3000 × 150` | 12-gon cyclotomic sidewalk corner |

---

## 3. STEP 11 — Furnished House & Rust Base Props (Toolgun + Koota Ready)

Query `Sandflow/sand3d-articraft` (articulated lids/doors/drawers) and `Sandflow/sand3d-simready` (static props) via DuckDB over HF Parquet as geometry references, then author clean, modern stylized CAD `sand3d` programs (`chamfer`/`fillet` bevels, real `cut`/`shell` recesses, crisp faceted silhouettes, and balanced architectural proportions).

Every prop carries dynamic SI `mass` (so a Toolgun can pick up, weld, hinge, or thruster it) plus SI-meter character IK `contactDots` in root `extras`:
```json
"extras": {
  "propRole": "sofa_3seat",
  "socketType": "floor",
  "contactDots": [
    { "role": "butt", "pos": [0.0, 0.45, 0.0] },
    { "role": "foot_l", "pos": [0.22, 0.0, 0.45] },
    { "role": "foot_r", "pos": [-0.22, 0.0, 0.45] }
  ]
}
```

| Room / Role | Module (`prop_*`) | `X × Depth × Height` (mm) | Mass (kg) | Articulation / IK Details |
| --- | --- | --- | --- | --- |
| **Living** | `prop_sofa_3seat` | `1800 × 800 × 850` | `48` | Seat + armrests + `butt`/`foot_l`/`foot_r` IK dots |
| **Living** | `prop_coffee_table` | `1100 × 600 × 450` | `18` | Top `surface` socket at `Y = 0.450 m` |
| **Living** | `prop_bookshelf` | `1000 × 400 × 2000` | `35` | Shelved recesses (`cut`) |
| **Bedroom** | `prop_bed_frame` | `1500 × 2000 × 750` | `55` | Headboard + mattress + `butt` IK dot |
| **Bedroom** | `prop_nightstand` | `500 × 450 × 650` | `14` | Prismatic drawer (`0..300 mm` `+Z`) |
| **Bedroom** | `prop_dresser` | `1100 × 500 × 950` | `38` | 2 prismatic drawers (`0..350 mm` `+Z`) |
| **Kitchen** | `prop_counter_sink` | `1500 × 650 × 900` | `45` | Basin `cut` + faucet + 2 revolute cabinet doors |
| **Kitchen** | `prop_fridge` | `800 × 750 × 1900` | `75` | 2 revolute doors (`freezer_door`, `fridge_door`, `0..110°`) |
| **Kitchen** | `prop_dining_table` | `1200 × 900 × 750` | `26` | Top `surface` socket at `Y = 0.750 m` |
| **Kitchen** | `prop_chair_wood` | `480 × 500 × 880` | `7` | `butt`/`foot_l`/`foot_r` IK dots |
| **Office** | `prop_office_desk` | `1400 × 700 × 750` | `32` | Kneehole `cut` + side drawer |
| **Office** | `prop_office_chair` | `560 × 560 × 960` | `12` | 5-star base + `butt`/`foot_l`/`foot_r` IK dots |
| **Office** | `prop_filing_cabinet` | `460 × 620 × 1320` | `28` | Top prismatic drawer (`0..450 mm`) |
| **Base / Garage** | `prop_workbench_tier2` | `1500 × 700 × 1100` | `65` | Rust/garage workbench: vise + pegboard + bottom shelf |
| **Base / Storage** | `prop_tool_cupboard` | `1000 × 600 × 1800` | `50` | Lockable tall base cabinet with **2 revolute doors** |
| **Base / Storage** | `prop_wooden_loot_crate` | `800 × 800 × 800` | `22` | Hinged lid (`revolute X`, `0..105°`) |
| **Base / Physics** | `prop_steel_barrel` | `580 × 580 × 880` | `25` | 12-gon ribbed drum (`cylinder` collider — prime Toolgun thruster/weld prop!) |
| **Base / Physics** | `prop_heavy_steel_crate` | `1000 × 1000 × 1000` | `85` | Stackable ribbed shipping cube |

---

## 4. STEP 12 — GTA Vice City / Moonstreet 2AM Bodega, Diner & Ocean Drive Pack

Match `riff/moonstreet_*` + `facade_deco` / `facade_shopfront` (clean stylized Art Deco stucco, real `chamfer`/`cut` profiles, chrome trim, emissive neon tubes via `KHR_materials_emissive_strength` in `extensionsUsed`, and crisp architectural silhouettes):

| Module | `X × Depth × Height` (mm) | Socket | Mass (kg) | Articulation / Emissive / IK Details |
| --- | --- | --- | --- | --- |
| `prop_arcade_cabinet` | `720 × 880 × 1920` | `floor` | `95` | Recessed angled CRT (emissive), lit marquee, twin sticks + `foot_l/r`, `hand_l/r` IK dots |
| `prop_vending_snack` | `950 × 850 × 1950` | `floor` | `130` | Recessed glass bay (`cut`), lit shelves, hinged bottom pickup flap (`revolute X`) |
| `prop_vending_soda` | `950 × 850 × 1950` | `floor` | `140` | Illuminated cyan/magenta drink panel |
| `prop_checkout_counter` | `1500 × 700 × 950` | `floor` | `55` | Bodega counter + retro cash register + impulse rack |
| `prop_display_rack` | `1200 × 500 × 1500` | `floor` | `30` | 4-tier bodega snack gondola |
| `prop_vending_cooler` | `900 × 750 × 2000` | `floor` | `115` | Bodega 2AM glass drink fridge, emissive interior + revolute glass door (`0..100°`) |
| `prop_diner_booth` | `1500 × 950 × 1000` | `floor` | `52` | Two-tone turquoise/cream vinyl bench + `butt`/`foot_l/r` IK dots |
| `prop_cafe_table` | `900 × 900 × 750` | `floor` | `20` | Chrome fluted column + pastel top |
| `prop_service_counter` | `1500 × 700 × 1050` | `floor` | `60` | Curved chrome speedline diner bar |
| `vice_jukebox_neon` | `900 × 650 × 1520` | `floor` | `90` | Arched Wurlitzer silhouette + pink/gold neon tube trim |
| `vice_palm_planter` | `1000 × 1000 × 3800` | `floor` | `160` | Octagonal deco concrete planter + curved segmented trunk + 7 low-poly fronds |
| `vice_neon_blade_sign` | `200 × 1200 × 1600` | `wall` | `28` | Projecting vertical Art Deco hotel/bodega sign + emissive neon border |
| `vice_awning_striped` | `3000 × 950 × 700` | `wall` | `24` | Scalloped storefront awning spanning one `3.000 m` wall bay |
| `vice_dumpster_hinged` | `1600 × 1100 × 1250` | `floor` | `145` | Alley steel dumpster with **2 revolute flip lids** (`0..135°`) |
| `vice_payphone_booth` | `700 × 700 × 2150` | `floor` | `65` | Street corner hood + handset + lit `PHONE` header |
| `vice_streetlamp_deco` | `450 × 450 × 4000` | `floor` | `90` | Stepped deco base + twin glowing sodium/neon heads |
| `vice_ceiling_fan` | `1200 × 1200 × 450` | `ceiling` | `9` | 4-blade tropical bodega ceiling fan (`revolute Y` spin joint) |

---

## 5. AutoClaw Workflow & Agent Swarm Execution Protocol

1. **Single-Worker Gate First (Step 9):**
   - Complete Step 9 in the single coordinator workspace before launching family workers.
   - Build `sand3d/export_khr.py` + update `sand3d/build_and_check.py`.
   - Run `.venv-sand3d/bin/python sand3d/build_and_check.py` until **21/21** existing pieces pass (`0` errors, implicit `[1, 1, 1]` scale, leaves at `Y >= 0`, doorway frames using multi-box jamb/lintel colliders).
   - Commit and push Step 9.
2. **Disk Queue (`sand3d/queue.json`) + `--only <id>`:**
   - Write every piece from Steps 10–12 into `sand3d/queue.json` (`[{"id": "...", "family": "c12_struct" | "roads" | "house_props" | "vice_pack", "dims_mm": [w, d, h], "ok": false}]`).
   - Add `--only <id>` to `sand3d/build_and_check.py` so workers verify single pieces in isolation.
3. **Parallel Agent Swarm (Steps 10–12):**
   - Spawn **4 specialist Swarm workers** (one per `family`), treating `sand3d/export_khr.py`, `tools/kitlib.py`, and `tools/anim.py` as **READ-ONLY**.
   - Coordinator runs the full-suite `build_and_check.py` + `render_previews.py` + `validate_external.sh`, updates `ASSETS.md` and `out_sand3d/manifest.json`, commits, and pushes.
