# Metropolis Work Orders 01 — C12 Architecture, Stairs, Porches/Windows, Cobble Roads & Skatepark

**Catalog File:** `docs/metropolis-work-orders/01-c12-architecture-and-roads.jsonl`  
**Total Actionable Pieces:** **204** (`126` `7b-auto` / `78` `hero-gemini`)  
**Placement Breakdown:** `183` `c12` · `3` `c12-hybrid` · `18` `metric`  
**Articulated Pieces (NO FAKE DOORS):** **48** pieces declaring **61** live `s3d.joint` physics mechanisms (`revolute` / `prismatic`)  
**Target Pipeline:** `sand3d` 1.7.0 → Khronos-VALID `.glb` (`build_and_check.py`) → `@khr3/c12` exact assembly (`c12_assembly_gate.py`) + KHR3 furnishing runtime.

## 1. Engineering Contract & C12 Socket Math

Every piece in this catalog honors CubicWave's exact cyclotomic C12 lattice (`@khr3/c12`), `sand3d` 1.7.0 material-preset table, and strict **NO FAKE DOORS** geometry contract:

- **Plan Lattice (`@khr3/c12`):** Grid step `STEP = 0.25 m` (`250 mm`), base module `SIDE = STOREY = 3000 mm` (`12` steps), exact coordinates in `(a + b*sqrt(3)) / 2^k`, integer yaw `0..11` (`30°` steps about `+Y` in glTF / `+Z` in `sand3d`).
- **Equilateral Triangle Cell (`3 m`):** Exact side `3000 mm`, exact altitude `1500 * sqrt(3) ≈ 2598.076 mm` (`dims_mm` records integer `2598`; `sand3d` programs use `1500 * math.sqrt(3)` verbatim, centroid at `(0, -500*sqrt(3)/2)` = `(0, -433.013 mm)`). Six triangles close a `6000 mm` hexagon with zero drift; `c12_stair_spiral_tri_*_3m` rotates `240°` across 15 treads so stacked spiral towers enter/exit clean on exact triangle edges.
- **Split-Level Vertical Datum Math:** Because `STEP = 250 mm`, half-storeys are exact lattice elevations (`ySteps = 6`, `1500 mm`):
  - **Basement slab datum:** `ySteps = 0` (`z = 0 mm`) — full `3000 mm` basement ceiling height (`c12_rambler_bsmt_wall_*`).
  - **Split-level entry vestibule & attached garage datum:** `ySteps = 6` (`z = 1500 mm`) — half-flight down (`10 x 150 mm`) to basement, half-flight up (`10 x 150 mm`) to main living level via `c12_stair_int_split_double_3x3`.
  - **Main rambler living/kitchen/bedroom datum:** `ySteps = 12` (`z = 3000 mm`), roof eave datum `ySteps = 24` (`z = 6000 mm`), 6:12 roof pitch rising `1500 mm` per `3000 mm` run (`ySteps = 6`).
- **Road & Sidewalk Datum Compatibility:** Matches existing `roads` / `c12_hill_roads` identically — roadway crown `100 mm` along `Y`, sidewalk height `150 mm` with `500 mm` granite curb band on `+X`, 1:4 hillside slopes rising `1500 mm` over `6000 mm` (`dims_mm = [6000, 6000, 1600]`), and `12` cul-de-sac `30°` pie wedges closing a `12 m` turnaround ring exactly.
- **Skatepark Datum Compatibility:** Extends `c12_skatepark` on its exact `200 mm` slab floor (`SLAB_H = 200`), shallow `1500 mm` deck, deep `2400 mm` competition bowl deck, and `3000–3600 mm` vert heights, using `PIECE_META = {"colliderMode": "trimesh"}` on curved transitions and individual tread solids on stair/hubba sets.
- **NO FAKE DOORS & Honest Apertures:** Every door, garage sectional door, cellar bulkhead, attic hatch, crawlspace hatch, electrical breaker cover, screen door, porch gate, storm door, patio slider, operable window sash/casement/hopper/awning/skylight, retractable awning, and counterweighted fire-escape drop mechanism splits its host wall into separate jamb/pier/lintel colliders and ships a named `s3d.joint(...)`. Fixed picture windows and open archways explicitly declare non-operable glazing or open pass-throughs.
- **Valid `sand3d` 1.7.0 Presets Only:** Every prompt uses strictly validated presets (`oak`, `walnut`, `pine`, `birch`, `steel`, `brushed_steel`, `chrome`, `aluminium`, `brass`, `copper`, `painted_metal`, `plastic`, `glossy_plastic`, `rubber`, `glass`, `ceramic`, `fabric`, `velvet`, `leather`, `marble`, `concrete`, `bark`, `leaf`, `moss`, `grass`, `rock`, `soil`, `sand`, `water`, `snow`, `foam`, `light`) — zero invalid material tokens.
- **Honest Placement Classes (`c12`, `c12-hybrid`, `metric`):** Pure lattice cells are `c12`; wall-root/grade-foot pieces with an SO(3) yard interface (`c12_rambler_bsmt_bulkhead_hood_3x3`, `c12_stair_deck_narrow_1500`, `c12_fire_escape_hinged_stair_3x3`) are honestly labeled `c12-hybrid`; wall/roof/aperture inserts (chimneys, dormers, awnings, egress inserts, steep loft/attic/bulkhead stairs, standalone posts, speed-bump strip) are `metric`.

## 2. Category Summary

| Category | Count | `7b-auto` | `hero-gemini` | Articulated Pieces | Primary Snap Interfaces |
| --- | ---: | ---: | ---: | ---: | --- |
| `c12_architecture` | 52 | 37 | 15 | 20 | 3 m / 6 m wall & slab edges, `ySteps = 0 / 6 / 12 / 24`, 6:12 roof ridge/eave |
| `c12_stairs` | 36 | 21 | 15 | 4 | 3 m square, 3x6 m rect, exact 3 m equilateral triangle (`2598.076 mm`), `1500 / 3000 mm` landings |
| `c12_porches_windows` | 44 | 28 | 16 | 24 | 3 m porch decks (`750 / 1500 mm`), 3 m window walls, `1200x1100 mm` egress aperture, 6:12 roof dormers |
| `c12_cobblestone_roads` | 38 | 26 | 12 | 0 | `100 mm` crowned roads (3x6 / 6x6), `150 mm` sidewalks, `30°/60°/90°/120°` exact yaw bends, 1:4 hills |
| `c12_skatepark` | 34 | 14 | 20 | 0 | `200 mm` bowl/plaza slab, `1500 / 2400 / 3000 / 3600 mm` deck lips, exact 3 m tri pockets |
| **Total** | **204** | **126** | **78** | **48** | **Zero overlap with `sand3d/queue.json` (411 existing IDs)** |

## 3. Kit 1 — American Contemporary Rambler House + Split-Level Basement (`c12_architecture`)

Composable 3 m / 6 m American contemporary rambler & split-level ranch house kit: poured basement foundation walls, sump & egress openings, Bilco-style cellar bulkhead, split-level entry vestibule, 1-car & 2-car operable attached garages, sage clapboard / charcoal board-and-batten / terracotta masonry exterior shells, interior drywall partitions with real hinged/pocket/closet doors, hallway cells, stairwell-cutout decks, full 6:12 hip/valley/gable/shed roof kit, chimneys, and hinged attic hatch.

### 1A. Basement Foundation, Slabs & Crawlspace (12 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_rambler_bsmt_slab_3x3` | `c12` | `floor` | `3000×3000×200` | — | 320 | `7b-auto` | basement, utility |
| `c12_rambler_bsmt_slab_sump_3x3` | `c12` | `floor` | `3000×3000×1200` | — | 640 | `7b-auto` | basement, utility |
| `c12_rambler_bsmt_wall_solid_3x3` | `c12` | `floor` | `3000×250×3000` | — | 420 | `7b-auto` | basement, exterior |
| `c12_rambler_bsmt_wall_half_3x1500` | `c12` | `floor` | `3000×250×1500` | — | 340 | `7b-auto` | basement, exterior, entry |
| `c12_rambler_bsmt_wall_egress_3x3` | `c12` | `floor` | `3000×250×3000` | — | 560 | `7b-auto` | basement, exterior, bedroom |
| `c12_rambler_bsmt_wall_walkout_door_3x3` | `c12` | `floor` | `3000×250×3000` | `bsmt_walkout_door_hinge` | 1150 | `7b-auto` | basement, exterior, backyard |
| `c12_rambler_bsmt_wall_bulkhead_3x3` | `c12` | `floor` | `3000×250×3000` | `cellar_inner_door_hinge` | 1080 | `7b-auto` | basement, exterior, utility |
| `c12_rambler_bsmt_lally_beam_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 680 | `7b-auto` | basement, utility, garage |
| `c12_rambler_bsmt_utility_alcove_3x3` | `c12` | `floor` | `3000×3000×3000` | `breaker_panel_door_hinge` | 1850 | `hero-gemini` | basement, utility |
| `c12_rambler_crawlspace_wall_3x1200` | `c12` | `floor` | `3000×250×1200` | — | 520 | `7b-auto` | basement, exterior |
| `c12_rambler_crawlspace_access_3x1200` | `c12` | `floor` | `3000×250×1200` | `crawlspace_hatch_hinge` | 760 | `7b-auto` | basement, exterior, utility |
| `c12_rambler_bsmt_bulkhead_hood_3x3` | `c12-hybrid` | `floor` | `1700×2200×1300` | `bulkhead_leaf_l_hinge`, `bulkhead_leaf_r_hinge` | 1650 | `hero-gemini` | exterior, basement, backyard |

### 1B. Split-Level Entry Vestibule & Attached Garage (10 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_rambler_split_vestibule_3x3` | `c12` | `floor` | `3000×3000×3000` | `front_entry_door_hinge` | 2100 | `hero-gemini` | entry, hallway, exterior |
| `c12_rambler_split_vestibule_coat_3x3` | `c12` | `floor` | `3000×3000×3000` | `coat_closet_l_hinge`, `coat_closet_r_hinge` | 1750 | `hero-gemini` | entry, hallway |
| `c12_rambler_garage_slab_3x6` | `c12` | `floor` | `3000×6000×200` | — | 420 | `7b-auto` | garage |
| `c12_rambler_garage_door_single_3x3` | `c12` | `floor` | `3000×240×3000` | `garage_single_raise` | 1850 | `hero-gemini` | garage, exterior |
| `c12_rambler_garage_door_double_6x3` | `c12` | `floor` | `6000×240×3000` | `garage_double_raise` | 2400 | `hero-gemini` | garage, exterior |
| `c12_rambler_garage_man_door_3x3` | `c12` | `floor` | `3000×220×3000` | `garage_man_door_hinge` | 1150 | `7b-auto` | garage, hallway, utility |
| `c12_rambler_garage_side_wall_3x3` | `c12` | `floor` | `3000×220×3000` | — | 620 | `7b-auto` | garage, exterior |
| `c12_rambler_garage_mudroom_3x3` | `c12` | `floor` | `3000×3000×3000` | `mudroom_yard_door_hinge` | 1950 | `hero-gemini` | garage, entry, utility, kitchen |
| `c12_rambler_garage_apron_6x3` | `c12` | `road` | `6000×3000×160` | — | 360 | `7b-auto` | exterior, garage, street |
| `c12_rambler_garage_storage_wall_3x3` | `c12` | `floor` | `3000×420×3000` | — | 740 | `7b-auto` | garage, utility |

### 1C. Contemporary Rambler Exterior Shell & Siding (10 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_rambler_wall_siding_3x3` | `c12` | `floor` | `3000×220×3000` | — | 580 | `7b-auto` | exterior, living, bedroom |
| `c12_rambler_wall_boardbatten_3x3` | `c12` | `floor` | `3000×220×3000` | — | 660 | `7b-auto` | exterior, living, entry |
| `c12_rambler_wall_masonry_base_3x3` | `c12` | `floor` | `3000×240×3000` | — | 720 | `7b-auto` | exterior, living, entry |
| `c12_rambler_wall_front_door_3x3` | `c12` | `floor` | `3000×240×3000` | `rambler_front_door_hinge` | 1650 | `hero-gemini` | exterior, entry, living |
| `c12_rambler_wall_back_patio_3x3` | `c12` | `floor` | `3000×240×3000` | `patio_slider_door_slide` | 1580 | `hero-gemini` | exterior, living, dining, backyard |
| `c12_rambler_wall_french_patio_3x3` | `c12` | `floor` | `3000×240×3000` | `french_patio_l_hinge`, `french_patio_r_hinge` | 1820 | `hero-gemini` | exterior, dining, living, backyard |
| `c12_rambler_wall_corner_trim_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 880 | `7b-auto` | exterior, living, bedroom |
| `c12_rambler_wall_half_gable_3x1500` | `c12` | `wall` | `3000×220×1500` | — | 460 | `7b-auto` | exterior, attic, roof |
| `c12_rambler_wall_full_gable_6x1500` | `c12` | `wall` | `6000×220×1500` | — | 640 | `7b-auto` | exterior, attic, roof |
| `c12_rambler_floor_main_3x3` | `c12` | `floor` | `3000×3000×200` | — | 340 | `7b-auto` | living, bedroom, dining, kitchen, hallway |

### 1D. Interior Partitions, Hallways & Real Doors (10 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_rambler_part_solid_3x3` | `c12` | `floor` | `3000×140×3000` | — | 320 | `7b-auto` | living, bedroom, hallway, kitchen, bathroom |
| `c12_rambler_part_door_left_3x3` | `c12` | `floor` | `3000×140×3000` | `int_door_left_hinge` | 1080 | `7b-auto` | hallway, bedroom, bathroom, living |
| `c12_rambler_part_door_center_3x3` | `c12` | `floor` | `3000×140×3000` | `int_door_center_hinge` | 1040 | `7b-auto` | hallway, bedroom, bathroom, utility |
| `c12_rambler_part_pocket_door_3x3` | `c12` | `floor` | `3000×160×3000` | `pocket_door_slide` | 1360 | `hero-gemini` | hallway, bathroom, kitchen, bedroom |
| `c12_rambler_part_closet_double_3x3` | `c12` | `floor` | `3000×160×3000` | `closet_door_l_hinge`, `closet_door_r_hinge` | 1540 | `hero-gemini` | bedroom, hallway |
| `c12_rambler_part_cased_arch_3x3` | `c12` | `floor` | `3000×140×3000` | — | 620 | `7b-auto` | living, dining, hallway |
| `c12_rambler_part_kitchen_pass_3x3` | `c12` | `floor` | `3000×340×3000` | — | 740 | `7b-auto` | kitchen, living, dining |
| `c12_rambler_hallway_straight_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 820 | `7b-auto` | hallway |
| `c12_rambler_hallway_tee_3x3` | `c12` | `floor` | `3000×3000×3000` | `linen_closet_door_hinge` | 1620 | `hero-gemini` | hallway |
| `c12_rambler_floor_stairwell_3x3` | `c12` | `floor` | `3000×3000×200` | — | 540 | `7b-auto` | hallway, living, basement |

### 1E. Pitched Roof Kit, Chimneys & Attic Access (10 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_rambler_roof_slope_3x3` | `c12` | `roof` | `3000×3000×1500` | — | 780 | `7b-auto` | roof, exterior, attic |
| `c12_rambler_roof_eave_overhang_3x3` | `c12` | `roof` | `3000×3500×1500` | — | 860 | `7b-auto` | roof, exterior |
| `c12_rambler_roof_hip_outer_3x3` | `c12` | `roof` | `3000×3000×1500` | — | 1120 | `hero-gemini` | roof, exterior |
| `c12_rambler_roof_valley_inner_3x3` | `c12` | `roof` | `3000×3000×1500` | — | 1180 | `hero-gemini` | roof, exterior |
| `c12_rambler_roof_ridge_cap_3x3` | `c12` | `roof` | `3000×3000×900` | — | 720 | `7b-auto` | roof, exterior, attic |
| `c12_rambler_roof_gable_end_3x3` | `c12` | `roof` | `3300×3000×1500` | — | 820 | `7b-auto` | roof, exterior |
| `c12_rambler_roof_shed_low_3x3` | `c12` | `roof` | `3000×3000×900` | — | 640 | `7b-auto` | roof, exterior, garage |
| `rambler_chimney_stack_ext_1200` | `metric` | `wall` | `1200×900×4500` | — | 920 | `7b-auto` | exterior, living, roof |
| `rambler_chimney_roof_cap_1200` | `metric` | `roof` | `1200×1200×1800` | — | 740 | `7b-auto` | roof, exterior |
| `c12_rambler_ceiling_attic_hatch_3x3` | `c12` | `ceiling` | `3000×3000×200` | `attic_hatch_hinge` | 860 | `7b-auto` | hallway, attic, ceiling |

## 4. Kit 2 — Building Stairs, Fire Escapes & Spiral Triangle Staircase (`c12_stairs`)

Complete vertical circulation catalog covering interior straight & carpeted flights, split-level single & dual half-flights, contemporary open-riser steel/timber stairs, left/right L-turns (including enterable under-stair closet!), compact & wide U-switchbacks, poured concrete & unfinished pine basement stairs, exterior timber deck stairs & concrete stoops, full urban steel fire escapes (balconies, flights, counterweighted drop ladder & pivoting lower flight, gooseneck roof ladder), AND the Rust-style 3 m equilateral-triangle spiral staircase family (timber CW/CCW, industrial steel, brutalist concrete + matching uncapped 240° cutout triangle floor).

### 2A. Rust-Style Spiral Triangle-Foundation Staircases (Exact C12 3m Cell) (5 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_stair_spiral_tri_timber_3m` | `c12` | `floor` | `3000×2598×3000` | — | 2400 | `hero-gemini` | hallway, living, basement, exterior |
| `c12_stair_spiral_tri_steel_3m` | `c12` | `floor` | `3000×2598×3000` | — | 2600 | `hero-gemini` | utility, basement, exterior, garage |
| `c12_stair_spiral_tri_concrete_3m` | `c12` | `floor` | `3000×2598×3000` | — | 2200 | `hero-gemini` | basement, exterior, hallway |
| `c12_stair_spiral_tri_ccw_3m` | `c12` | `floor` | `3000×2598×3000` | — | 2400 | `hero-gemini` | hallway, living, basement |
| `c12_stair_tri_well_floor_3m` | `c12` | `floor` | `3000×2598×1200` | — | 1180 | `hero-gemini` | hallway, living, basement |

### 2B. Interior Straight, Split-Level & Open-Riser Timber Stairs (9 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_stair_int_straight_3x6` | `c12` | `floor` | `3000×6000×3000` | — | 1680 | `7b-auto` | hallway, living, entry |
| `c12_stair_int_straight_compact_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 1320 | `7b-auto` | hallway, living, basement |
| `c12_stair_int_split_half_3x3` | `c12` | `floor` | `3000×3000×1500` | — | 1260 | `7b-auto` | entry, hallway, living |
| `c12_stair_int_split_double_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 2350 | `hero-gemini` | entry, hallway, basement, living |
| `c12_stair_open_riser_mono_3x6` | `c12` | `floor` | `3000×6000×3000` | — | 2150 | `hero-gemini` | living, entry, hallway |
| `c12_stair_open_riser_timber_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 1480 | `7b-auto` | living, hallway, basement, exterior |
| `c12_stair_open_riser_split_3x3` | `c12` | `floor` | `3000×3000×1500` | — | 1740 | `hero-gemini` | entry, living, hallway |
| `c12_stair_int_carpet_runner_3x6` | `c12` | `floor` | `3000×6000×3000` | — | 1780 | `7b-auto` | hallway, entry, living |
| `stair_loft_steep_1200` | `metric` | `floor` | `1000×2100×3000` | — | 1120 | `7b-auto` | attic, bedroom, living, utility |

### 2C. Interior L-Turn & U-Switchback Stairs (7 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_stair_l_turn_timber_l_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 1640 | `7b-auto` | hallway, living, entry |
| `c12_stair_l_turn_timber_r_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 1640 | `7b-auto` | hallway, living, entry |
| `c12_stair_l_turn_closet_3x3` | `c12` | `floor` | `3000×3000×3000` | `under_stair_door_hinge` | 2240 | `hero-gemini` | hallway, living, entry |
| `c12_stair_u_switchback_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 2180 | `hero-gemini` | hallway, entry, basement |
| `c12_stair_u_switchback_3x6` | `c12` | `floor` | `3000×6000×3000` | — | 2480 | `hero-gemini` | hallway, entry, utility |
| `c12_stair_u_timber_open_3x6` | `c12` | `floor` | `3000×6000×3000` | — | 2320 | `hero-gemini` | entry, living, hallway |
| `stair_attic_pulldown_1400` | `metric` | `ceiling` | `760×1400×3000` | `attic_ladder_hinge` | 1620 | `hero-gemini` | hallway, attic, garage |

### 2D. Concrete Basement & Cellar Bulkhead Stairs (4 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_stair_bsmt_concrete_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 1180 | `7b-auto` | basement, utility |
| `c12_stair_bsmt_split_concrete_3x3` | `c12` | `floor` | `3000×3000×1500` | — | 980 | `7b-auto` | basement, entry, garage |
| `c12_stair_bsmt_open_pine_3x3` | `c12` | `floor` | `3000×3000×3000` | — | 1150 | `7b-auto` | basement, utility |
| `stair_cellar_bulkhead_1400` | `metric` | `floor` | `1400×2200×1500` | — | 940 | `7b-auto` | basement, exterior, backyard |

### 2E. Exterior Deck Stairs, Stoops & Railings (5 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_stair_deck_wide_3x3` | `c12` | `floor` | `3000×3000×1500` | — | 1460 | `7b-auto` | exterior, porch, backyard |
| `c12_stair_deck_narrow_1500` | `c12-hybrid` | `floor` | `1500×2600×1500` | — | 1120 | `7b-auto` | exterior, porch, backyard |
| `c12_stair_deck_l_turn_3x3` | `c12` | `floor` | `3000×3000×1500` | — | 1680 | `7b-auto` | exterior, porch, backyard |
| `c12_stair_stoop_concrete_3x1500` | `c12` | `floor` | `3000×1500×750` | — | 920 | `7b-auto` | exterior, entry, porch |
| `c12_stair_guardrail_3m` | `c12` | `floor` | `3000×120×1050` | — | 580 | `7b-auto` | hallway, living, porch |

### 2F. Steel Fire Escapes & Exterior Escape Ladders (6 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_fire_escape_balcony_3x1500` | `c12` | `wall` | `3000×1500×1450` | — | 1340 | `7b-auto` | exterior, alley, street |
| `c12_fire_escape_flight_3x3` | `c12` | `floor` | `3000×1200×3000` | — | 1480 | `7b-auto` | exterior, alley, street |
| `fire_escape_drop_ladder_3m` | `metric` | `wall` | `850×520×3200` | `fire_ladder_drop` | 1240 | `hero-gemini` | exterior, alley, street |
| `c12_fire_escape_hinged_stair_3x3` | `c12-hybrid` | `wall` | `950×2600×3000` | `fire_stair_swing` | 1880 | `hero-gemini` | exterior, alley, street |
| `fire_escape_roof_ladder_3m` | `metric` | `wall` | `720×620×3500` | — | 860 | `7b-auto` | exterior, roof, alley |
| `c12_stair_landing_ext_steel_3x3` | `c12` | `floor` | `3000×3000×4050` | — | 1320 | `7b-auto` | exterior, alley, garage, utility |

## 5. Kit 3 — Porches, Wrap-Around Decks, Breezeways, Dormers, Awnings & Operable Windows (`c12_porches_windows`)

Rich suburban and urban exterior-envelope kit: raised 750 mm & elevated 1500 mm wrap-around porch decks (square, corner-wrap, 3 m triangle), Craftsman shed/gable/hip porch roofs, screened-in porch wall & hinged screen door, front & cascading corner steps, picket railings & gate, open/enclosed/pergola breezeways, gable/shed/eyebrow dormers & venting skylight, metal/glass/retractable-fabric awnings, 30°-canted bay / garden box / 5-lite bow / corner wrap windows, complete basement egress casement + corrugated/concrete/grated window wells + hopper window, and a full 10-piece front-way operable window & dual storm-entry wall suite.

### 3A. House Porches, Wrap-Around Decks & Screened Porches (14 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_porch_deck_3x3` | `c12` | `floor` | `3000×3000×750` | — | 760 | `7b-auto` | porch, exterior, entry |
| `c12_porch_deck_corner_wrap_3x3` | `c12` | `floor` | `3000×3000×750` | — | 880 | `7b-auto` | porch, exterior, backyard |
| `c12_porch_deck_high_3x3` | `c12` | `floor` | `3000×3000×1500` | — | 840 | `7b-auto` | porch, backyard, exterior |
| `c12_porch_deck_tri_3m` | `c12` | `floor` | `3000×2598×750` | — | 740 | `7b-auto` | porch, backyard, exterior |
| `c12_porch_roof_shed_3x3` | `c12` | `floor` | `3000×3000×3600` | — | 1340 | `7b-auto` | porch, exterior, entry |
| `c12_porch_roof_gable_entry_3x3` | `c12` | `floor` | `3000×3000×4100` | — | 1680 | `hero-gemini` | porch, entry, exterior |
| `c12_porch_roof_corner_hip_3x3` | `c12` | `floor` | `3000×3000×3600` | — | 1540 | `hero-gemini` | porch, exterior |
| `c12_porch_screen_wall_3x3` | `c12` | `floor` | `3000×160×2400` | — | 680 | `7b-auto` | porch, exterior, backyard |
| `c12_porch_screen_door_3x3` | `c12` | `floor` | `3000×160×2400` | `screen_door_hinge` | 1120 | `7b-auto` | porch, exterior, entry, backyard |
| `c12_porch_steps_front_3x1500` | `c12` | `floor` | `3000×1500×1450` | — | 1040 | `7b-auto` | porch, entry, exterior |
| `c12_porch_steps_corner_3x3` | `c12` | `floor` | `3000×3000×750` | — | 1320 | `hero-gemini` | porch, exterior, backyard |
| `c12_porch_railing_picket_3m` | `c12` | `floor` | `3000×140×950` | — | 640 | `7b-auto` | porch, exterior, backyard |
| `c12_porch_railing_gate_1500` | `c12` | `floor` | `1500×140×950` | `porch_gate_hinge` | 760 | `7b-auto` | porch, exterior, backyard |
| `porch_post_craftsman_3m` | `metric` | `floor` | `400×400×2400` | — | 540 | `7b-auto` | porch, exterior, entry |

### 3B. Breezeways & Covered Walkways (3 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_breezeway_open_3x3` | `c12` | `floor` | `3000×3000×3750` | — | 1120 | `7b-auto` | porch, exterior, garage, entry |
| `c12_breezeway_enclosed_3x3` | `c12` | `floor` | `3000×3000×3750` | `breezeway_door_hinge` | 2050 | `hero-gemini` | porch, entry, garage, hallway |
| `c12_breezeway_pergola_3x3` | `c12` | `floor` | `3000×3000×2750` | — | 920 | `7b-auto` | porch, backyard, exterior |

### 3C. Roof Dormers & Awnings (8 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `dormer_gable_single_1800` | `metric` | `roof` | `1800×2100×1850` | `dormer_sash_slide` | 1640 | `hero-gemini` | roof, attic, exterior |
| `c12_dormer_shed_double_3000` | `c12` | `roof` | `3000×2200×1750` | `dormer_win_l_slide`, `dormer_win_r_slide` | 1920 | `hero-gemini` | roof, attic, exterior, bedroom |
| `dormer_eyebrow_1800` | `metric` | `roof` | `1800×1800×1150` | `eyebrow_hopper_hinge` | 1480 | `hero-gemini` | roof, attic, exterior |
| `dormer_skylight_vent_1200` | `metric` | `roof` | `1200×1500×420` | `roof_skylight_hinge` | 920 | `7b-auto` | roof, attic, living, bathroom |
| `awning_metal_window_1500` | `metric` | `wall` | `1500×750×560` | — | 680 | `7b-auto` | exterior, living, kitchen |
| `awning_door_hood_1800` | `metric` | `wall` | `1800×1050×520` | — | 720 | `7b-auto` | exterior, entry, porch |
| `c12_awning_fabric_retract_3000` | `c12` | `wall` | `3000×1850×460` | `awning_extend_slide` | 1420 | `hero-gemini` | exterior, porch, backyard |
| `c12_awning_storefront_slope_3000` | `c12` | `wall` | `3000×1100×860` | — | 680 | `7b-auto` | exterior, entry, street |

### 3D. Bay Windows & Bow Windows (4 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_win_bay_canted_3x3` | `c12` | `floor` | `3000×860×3000` | `bay_casement_l_hinge`, `bay_casement_r_hinge` | 2450 | `hero-gemini` | living, dining, exterior |
| `c12_win_bay_box_garden_3x3` | `c12` | `floor` | `3000×680×3000` | `garden_vent_l_slide`, `garden_vent_r_slide` | 1980 | `hero-gemini` | kitchen, exterior |
| `c12_win_bow_five_lite_3x3` | `c12` | `floor` | `3000×740×3000` | `bow_casement_l_hinge`, `bow_casement_r_hinge` | 2650 | `hero-gemini` | living, exterior |
| `c12_win_bay_corner_wrap_3x3` | `c12` | `floor` | `3000×3000×3000` | `corner_awning_hinge` | 2120 | `hero-gemini` | living, dining, exterior |

### 3E. Basement Egress Windows & Window Wells (5 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `egress_casement_win_1200` | `metric` | `wall` | `1200×260×1100` | `egress_casement_hinge` | 960 | `7b-auto` | basement, bedroom, exterior |
| `egress_well_corrugated_1500` | `metric` | `floor` | `1500×960×1350` | — | 1120 | `7b-auto` | exterior, basement, backyard |
| `egress_well_concrete_1500` | `metric` | `floor` | `1500×1080×1350` | — | 880 | `7b-auto` | exterior, basement, backyard |
| `egress_well_grate_1500` | `metric` | `floor` | `1500×960×1400` | `egress_grate_hinge` | 1380 | `7b-auto` | exterior, basement, backyard |
| `c12_win_bsmt_hopper_wall_3x3` | `c12` | `floor` | `3000×250×3000` | `bsmt_hopper_hinge` | 1080 | `7b-auto` | basement, utility, exterior |

### 3F. Front-Way & Residential Operable Windows (10 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_win_wall_double_hung_3x3` | `c12` | `floor` | `3000×240×3000` | `sash_lower_slide`, `sash_upper_slide` | 1560 | `hero-gemini` | living, bedroom, exterior |
| `c12_win_wall_double_hung_twin_3x3` | `c12` | `floor` | `3000×240×3000` | `twin_sash_l_slide`, `twin_sash_r_slide` | 1820 | `hero-gemini` | living, bedroom, exterior |
| `c12_win_wall_slider_horiz_3x3` | `c12` | `floor` | `3000×240×3000` | `horiz_sash_slide` | 1240 | `7b-auto` | bedroom, living, exterior |
| `c12_win_wall_picture_flank_3x3` | `c12` | `floor` | `3000×240×3000` | `flank_casement_l_hinge`, `flank_casement_r_hinge` | 1940 | `hero-gemini` | living, dining, exterior |
| `c12_win_wall_picture_fixed_3x3` | `c12` | `floor` | `3000×240×3000` | — | 940 | `7b-auto` | living, dining, exterior |
| `c12_win_wall_casement_double_3x3` | `c12` | `floor` | `3000×240×3000` | `casement_l_hinge`, `casement_r_hinge` | 1480 | `7b-auto` | living, bedroom, dining, exterior |
| `c12_win_wall_awning_kitchen_3x3` | `c12` | `floor` | `3000×240×3000` | `kitchen_awning_hinge` | 1180 | `7b-auto` | kitchen, exterior |
| `c12_win_wall_clerestory_3x3` | `c12` | `floor` | `3000×240×3000` | `clerestory_hinge` | 1120 | `7b-auto` | living, hallway, bedroom, exterior |
| `c12_win_wall_bathroom_frosted_3x3` | `c12` | `floor` | `3000×240×3000` | `bath_sash_slide` | 1060 | `7b-auto` | bathroom, exterior |
| `c12_win_wall_storm_entry_3x3` | `c12` | `floor` | `3000×280×3000` | `main_entry_door_hinge`, `storm_door_hinge` | 1960 | `hero-gemini` | entry, exterior, porch |

## 6. Kit 4 — Cobblestone C12 Snap Roads, Bends, Intersections, Alleys & Sidewalks (`c12_cobblestone_roads`)

Drop-in heritage cobble road & sidewalk expansion engineered to mate flush with CubicWave's existing asphalt `roads` (`100 mm` crown) and `sidewalk_3x6` (`150 mm` height) plus `c12_hill_roads` (`1500 mm` / `6000 mm` 1:4 hills): 3x6 & 6x6 straights, asphalt-to-cobble transition, embedded streetcar rails, exact 30°/60°/90° bends, 4-way/T/120°-Y intersections, flat & raised crosswalks, 12-wedge exact C12 cul-de-sac ring + center island, paved sidewalks with corners/curb-ramps/driveways, dished back-alleys + vaulted alley archway, square & triangle plaza tiles, speed bumps, storm drains, bollards, and 1:4 hillside cobble slopes.

### 4A. Straight Cobble Roads & Asphalt Transitions (5 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_cobble_road_straight_6x6` | `c12` | `road` | `6000×6000×100` | — | 1120 | `7b-auto` | street, exterior, town_square |
| `c12_cobble_road_straight_3x6` | `c12` | `road` | `3000×6000×100` | — | 840 | `7b-auto` | street, alley, exterior |
| `c12_cobble_road_straight_3x3` | `c12` | `road` | `3000×3000×100` | — | 620 | `7b-auto` | street, alley, plaza |
| `c12_cobble_road_asphalt_trans_6x3` | `c12` | `road` | `6000×3000×100` | — | 740 | `7b-auto` | street, exterior |
| `c12_cobble_road_tram_track_6x6` | `c12` | `road` | `6000×6000×100` | — | 1280 | `7b-auto` | street, town_square, exterior |

### 4B. Exact C12 30°, 60° & 90° Cobble Bends (6 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_cobble_road_bend_30_6x6` | `c12` | `road` | `6000×6000×100` | — | 1380 | `hero-gemini` | street, exterior |
| `c12_cobble_road_bend_60_6x6` | `c12` | `road` | `6000×6000×100` | — | 1520 | `hero-gemini` | street, exterior |
| `c12_cobble_road_bend_90_6x6` | `c12` | `road` | `6000×6000×100` | — | 1460 | `hero-gemini` | street, exterior, town_square |
| `c12_cobble_road_bend_30_3x6` | `c12` | `road` | `3000×6000×100` | — | 1120 | `hero-gemini` | street, alley, exterior |
| `c12_cobble_road_bend_60_3x3` | `c12` | `road` | `3000×3000×100` | — | 980 | `hero-gemini` | alley, street, exterior |
| `c12_cobble_road_bend_90_3x3` | `c12` | `road` | `3000×3000×100` | — | 880 | `7b-auto` | alley, street, exterior |

### 4C. Intersections, Crosswalks & Cul-De-Sac Wedges (8 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_cobble_road_intersect_4way_6x6` | `c12` | `road` | `6000×6000×100` | — | 1180 | `7b-auto` | street, town_square, exterior |
| `c12_cobble_road_intersect_tee_6x6` | `c12` | `road` | `6000×6000×100` | — | 1140 | `7b-auto` | street, exterior |
| `c12_cobble_road_intersect_y120_6x6` | `c12` | `road` | `6000×6000×100` | — | 1560 | `hero-gemini` | street, town_square, exterior |
| `c12_cobble_road_crosswalk_6x6` | `c12` | `road` | `6000×6000×100` | — | 1160 | `7b-auto` | street, town_square, exterior |
| `c12_cobble_road_crosswalk_raised_6x6` | `c12` | `road` | `6000×6000×150` | — | 1280 | `7b-auto` | street, town_square, exterior |
| `c12_cobble_culdesac_wedge_30_6m` | `c12` | `road` | `3120×6000×150` | — | 1340 | `hero-gemini` | street, exterior |
| `c12_cobble_culdesac_island_6x6` | `c12` | `road` | `6000×6000×360` | — | 1040 | `7b-auto` | street, exterior, park |
| `c12_cobble_culdesac_neck_6x3` | `c12` | `road` | `6000×3000×150` | — | 920 | `7b-auto` | street, exterior |

### 4D. Cobble Sidewalks, Curbs, Alleys & Plazas (10 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_cobble_sidewalk_3x6` | `c12` | `road` | `3000×6000×150` | — | 920 | `7b-auto` | street, exterior, town_square |
| `c12_cobble_sidewalk_3x3` | `c12` | `road` | `3000×3000×150` | — | 680 | `7b-auto` | street, exterior, town_square |
| `c12_cobble_sidewalk_corner_90_3x3` | `c12` | `road` | `3000×3000×150` | — | 880 | `7b-auto` | street, exterior, town_square |
| `c12_cobble_sidewalk_corner_30_3x3` | `c12` | `road` | `3000×3000×150` | — | 940 | `hero-gemini` | street, exterior |
| `c12_cobble_sidewalk_curb_ramp_3x6` | `c12` | `road` | `3000×6000×150` | — | 960 | `7b-auto` | street, exterior, town_square |
| `c12_cobble_sidewalk_driveway_3x6` | `c12` | `road` | `3000×6000×150` | — | 920 | `7b-auto` | street, exterior, garage |
| `c12_cobble_alley_straight_3x6` | `c12` | `road` | `3000×6000×140` | — | 880 | `7b-auto` | alley, exterior |
| `c12_cobble_alley_arch_entry_3x3` | `c12` | `road` | `3000×3000×3200` | — | 1580 | `hero-gemini` | alley, street, town_square |
| `c12_cobble_plaza_fan_3x3` | `c12` | `road` | `3000×3000×150` | — | 820 | `7b-auto` | plaza, town_square, exterior |
| `c12_cobble_plaza_tri_3m` | `c12` | `road` | `3000×2598×150` | — | 680 | `7b-auto` | plaza, town_square, exterior |

### 4E. Speed Bumps, Storm Drains, Curbs & Hill Slopes (9 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_cobble_speed_bump_6x6` | `c12` | `road` | `6000×6000×190` | — | 1180 | `7b-auto` | street, exterior |
| `cobble_speed_bump_strip_3m` | `metric` | `road` | `3000×460×80` | — | 520 | `7b-auto` | street, garage, alley |
| `c12_cobble_storm_drain_6x6` | `c12` | `road` | `6000×6000×100` | — | 1280 | `7b-auto` | street, exterior |
| `c12_cobble_sidewalk_drain_3x6` | `c12` | `road` | `3000×6000×150` | — | 980 | `7b-auto` | street, exterior |
| `c12_cobble_gutter_channel_3x1` | `c12` | `road` | `3000×600×120` | — | 620 | `7b-auto` | street, alley, plaza |
| `c12_cobble_curb_bollard_3x1` | `c12` | `road` | `3000×500×960` | — | 940 | `7b-auto` | street, plaza, town_square |
| `c12_cobble_hill_slope_6x6` | `c12` | `road` | `6000×6000×1600` | — | 1540 | `hero-gemini` | street, exterior |
| `c12_cobble_hill_toe_6x6` | `c12` | `road` | `6000×6000×1600` | — | 1640 | `hero-gemini` | street, exterior |
| `c12_cobble_hill_crest_6x6` | `c12` | `road` | `6000×6000×1600` | — | 1640 | `hero-gemini` | street, exterior |

## 7. Kit 5 — Skatepark Expansions (`c12_skatepark`)

Competition & street-plaza expansion built directly on CubicWave's `200 mm` skatepark slab datum (`c12_skatepark`): 2400 mm deep bowls (straight wall, 90° corner, 3 m equilateral-triangle 60° pocket, convex hip, shallow-to-deep waterfall, drained-pool shallow steps, 6x6 m over-vert concrete cradle, drain floor), timber mini-ramp, 9x3 m competition vert half-pipe, midi spine transfer, vert extensions & arched headwall crest, wallride bank, upper walkways, 3x6 m Euro-gaps (plain & rail/hubba), mega roll-in, pyramid corner quadrants, double-set & curved/kinked hubbas, manual pads, C-ledge, planter ledge, and flat-down / flat-down-flat / rainbow / A-frame / pole-jam kinked rails.

### 5A. Deep Pool & Competition Bowls (8 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_skate_deep_bowl_wall_3x3` | `c12` | `floor` | `3000×3000×2400` | — | 1680 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_deep_bowl_corner_sq_3x3` | `c12` | `floor` | `3000×3000×2400` | — | 2400 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_deep_bowl_corner_tri_3m` | `c12` | `floor` | `3000×2598×2400` | — | 2350 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_deep_bowl_hip_3x3` | `c12` | `floor` | `3000×3000×2400` | — | 2200 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_deep_bowl_waterfall_3x3` | `c12` | `floor` | `3000×3000×1100` | — | 1340 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_bowl_pool_stairs_3x3` | `c12` | `floor` | `3000×3000×1500` | — | 1780 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_bowl_cradle_oververt_6x6` | `c12` | `floor` | `6000×6000×3600` | — | 3800 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_bowl_flat_floor_3x3` | `c12` | `floor` | `3000×3000×200` | — | 380 | `7b-auto` | skatepark, park, exterior |

### 5B. Half-Pipes, Mini-Ramps & Vert Extensions (7 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_skate_miniramp_6x3` | `c12` | `floor` | `6000×3000×1200` | — | 2150 | `hero-gemini` | skatepark, backyard, park |
| `c12_skate_halfpipe_vert_9x3` | `c12` | `floor` | `9000×3000×4650` | — | 3400 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_halfpipe_spine_9x3` | `c12` | `floor` | `9000×3000×1800` | — | 2750 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_vert_extension_3x3` | `c12` | `floor` | `3000×3000×2100` | — | 1580 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_vert_crest_3x3` | `c12` | `floor` | `3000×3000×2700` | — | 1760 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_wallride_bank_3x3` | `c12` | `floor` | `3000×3000×2500` | — | 1480 | `hero-gemini` | skatepark, street, park |
| `c12_skate_deck_walkway_3x3` | `c12` | `floor` | `3000×3000×2550` | — | 740 | `7b-auto` | skatepark, park, exterior |

### 5C. Euro-Gaps, Pyramid Hips & Roll-Ins (5 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_skate_eurogap_3x6` | `c12` | `floor` | `3000×6000×1500` | — | 920 | `7b-auto` | skatepark, park, exterior |
| `c12_skate_eurogap_rail_3x6` | `c12` | `floor` | `3000×6000×1950` | — | 1480 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_rollin_mega_3x6` | `c12` | `floor` | `3000×6000×3000` | — | 1640 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_rollin_bank_3x3` | `c12` | `floor` | `3000×3000×1500` | — | 740 | `7b-auto` | skatepark, park, exterior |
| `c12_skate_pyramid_corner_3x3` | `c12` | `floor` | `3000×3000×1100` | — | 860 | `7b-auto` | skatepark, park, exterior |

### 5D. Hubbas & Stair-Set Obstacles (5 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_skate_hubba_double_set_3x6` | `c12` | `floor` | `3000×6000×1920` | — | 1960 | `hero-gemini` | skatepark, park, street |
| `c12_skate_hubba_kinked_3x6` | `c12` | `floor` | `3000×6000×1920` | — | 1540 | `7b-auto` | skatepark, park, street |
| `c12_skate_hubba_bank_3x3` | `c12` | `floor` | `3000×3000×1400` | — | 880 | `7b-auto` | skatepark, park, exterior |
| `c12_skate_stair_gap_4_set_3x3` | `c12` | `floor` | `3000×3000×1480` | — | 1120 | `7b-auto` | skatepark, plaza, street |
| `c12_skate_stair_curved_hubba_3x6` | `c12` | `floor` | `3000×6000×1920` | — | 2180 | `hero-gemini` | skatepark, plaza, park |

### 5E. Street Ledges, Manual Pads & Kinked Rails (9 items)

| ID | Class | Mount | Dims (mm) | Joints | Tris | Tier | Roles |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `c12_skate_ledge_manual_pad_3x3` | `c12` | `floor` | `3000×3000×680` | — | 760 | `7b-auto` | skatepark, plaza, park |
| `c12_skate_ledge_curved_3x3` | `c12` | `floor` | `3000×3000×680` | — | 1260 | `hero-gemini` | skatepark, plaza, park |
| `c12_skate_ledge_bank_to_ledge_3x6` | `c12` | `floor` | `3000×6000×1380` | — | 1060 | `7b-auto` | skatepark, park, exterior |
| `c12_skate_ledge_planter_3x3` | `c12` | `floor` | `3000×3000×760` | — | 920 | `7b-auto` | skatepark, plaza, park |
| `c12_skate_rail_flat_down_3x6` | `c12` | `floor` | `3000×6000×1950` | — | 1180 | `7b-auto` | skatepark, park, street |
| `c12_skate_rail_flat_down_flat_3x6` | `c12` | `floor` | `3000×6000×1950` | — | 1280 | `7b-auto` | skatepark, park, street |
| `c12_skate_rail_rainbow_3x3` | `c12` | `floor` | `3000×3000×1080` | — | 1320 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_rail_aframe_3x6` | `c12` | `floor` | `3000×6000×1380` | — | 1540 | `hero-gemini` | skatepark, park, exterior |
| `c12_skate_rail_polejam_3x3` | `c12` | `floor` | `3000×3000×1180` | — | 840 | `7b-auto` | skatepark, street, alley |

## 8. Canonical Split-Level Rambler Composition Example

A complete enterable `9 m × 12 m` American contemporary split-level rambler assembles cleanly on exact `@khr3/c12` lattice coordinates:

1. **Basement (`ySteps = 0`, `z = 0 mm`):** 2×3 grid of `c12_rambler_bsmt_slab_3x3` + `c12_rambler_bsmt_slab_sump_3x3`, perimeter `c12_rambler_bsmt_wall_solid_3x3`, `c12_rambler_bsmt_wall_egress_3x3` paired with `egress_casement_win_1200` + `egress_well_corrugated_1500`, rear `c12_rambler_bsmt_wall_walkout_door_3x3`, central `c12_rambler_bsmt_lally_beam_3x3`, and `c12_rambler_bsmt_utility_alcove_3x3`.
2. **Split Entry & Attached Garage (`ySteps = 6`, `z = 1500 mm`):** Front `c12_rambler_split_vestibule_3x3` opening into `c12_stair_int_split_double_3x3` (down to basement, up to main floor); adjoining 6×6 m garage built from two `c12_rambler_garage_slab_3x6`, `c12_rambler_garage_door_double_6x3`, `c12_rambler_garage_man_door_3x3`, and `c12_rambler_garage_apron_6x3` connecting to `c12_cobble_sidewalk_driveway_3x6`.
3. **Main Rambler Level (`ySteps = 12`, `z = 3000 mm`):** `c12_rambler_floor_main_3x3` + `c12_rambler_floor_stairwell_3x3`, exterior envelope mixing `c12_rambler_wall_siding_3x3`, `c12_win_wall_picture_flank_3x3`, `c12_win_bay_canted_3x3`, `c12_win_wall_double_hung_3x3`, and rear `c12_rambler_wall_back_patio_3x3` opening onto elevated `c12_porch_deck_high_3x3` + `c12_stair_deck_wide_3x3`; interior rooms partitioned with `c12_rambler_part_door_left_3x3`, `c12_rambler_part_pocket_door_3x3`, `c12_rambler_part_closet_double_3x3`, `c12_rambler_hallway_straight_3x3`, and `c12_rambler_hallway_tee_3x3`.
4. **Roof & Front Porch (`ySteps = 24`, `z = 6000 mm`):** `c12_rambler_ceiling_attic_hatch_3x3`, 6:12 roof deck built from `c12_rambler_roof_eave_overhang_3x3`, `c12_rambler_roof_ridge_cap_3x3`, `c12_rambler_roof_hip_outer_3x3`, `c12_rambler_roof_valley_inner_3x3`, `dormer_gable_single_1800`, and `rambler_chimney_stack_ext_1200`; front entry dressed with `c12_porch_roof_gable_entry_3x3`, `c12_porch_roof_shed_3x3`, and `c12_porch_steps_front_3x1500`.

