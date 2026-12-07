# 03 — Residential Furniture, Bedding, Fixtures, Appliances, Blinds & House Plants

> **Companion JSONL:** `docs/metropolis-work-orders/03-residential-furniture-and-sets.jsonl`  
> **Engine Target:** `sand3d` 1.7.0 (`out_sand3d/*.glb`) + KHR3 Automatic House-Furnishing Pipeline  
> **Quality Rule:** **NO FAKE DOORS, DRAWERS, LIDS, OR BLINDS.** Every door, drawer, cabinet leaf, toilet seat/lid, appliance door, recliner back/footrest, drop-leaf, tilt mirror, swivel barstool, vertical blind track, horizontal Venetian/roller shade, and draped curtain panel declares real `revolute` or `prismatic` joints.

## Summary Metrics

- **Total Unique Items:** `250` (zero overlap with all `411` existing IDs in `sand3d/queue.json`)
- **Tier Breakdown:** `194` `7b-auto` | `56` `hero-gemini`
- **Articulated Items:** `112` items declaring `228` total real joints (`revolute` / `prismatic`)
- **Placement Classes:** `249` `metric` | `1` `c12`
- **Triangle Budget Range:** `140`–`2100` triangles (Kolmo crisp-silhouette low-to-mid poly discipline, `>= 10 mm` minimum thickness)
- **Mount Surfaces:** `floor` (166), `wall` (29), `window` (22), `bed` (17), `countertop` (12), `shelf` (3), `ceiling` (1)

| Category | Count | `7b-auto` | `hero-gemini` | Articulated Items |
|---|---:|---:|---:|---:|
| `living_room` (1. Living Room Sets) | 58 | 47 | 11 | 16 |
| `bedroom_and_bedding` (2. Bedroom Sets (Frames, Separate Bedding, Pillows & Casegoods)) | 52 | 41 | 11 | 23 |
| `bathroom` (3. Whole Bathroom Sets) | 44 | 33 | 11 | 19 |
| `kitchen_and_dining` (4. Kitchen & Dining Sets) | 53 | 38 | 15 | 36 |
| `blinds_and_plants` (5. Window Blinds, Curtains & House Plants) | 43 | 35 | 8 | 18 |
| **Total** | **250** | **194** | **56** | **112** |

## Automatic House-Furnishing Contract

Every asset in this catalog obeys a deterministic coordinate, clearance, and pairing contract so the automatic house-furnishing solver can place complete residential sets without hand-tuned offsets:

1. **Axes & Wall Alignment (`sand3d` Z-up -> glTF Y-up):**
   - Resting base sits at `z = 0` (`floor`, `bed`, `countertop`, `shelf` props); hanging ceiling plants anchor at top `z = H`.
   - Functional front faces `-Y` (glTF `+Z`), and the wall-flush rear face lies at `+Y` (corner pieces align flush against perpendicular `+X` and `+Y` walls with open faces toward `-X/-Y`).
   - All dimensions are exact positive integers in millimetres (`dims_mm: [W, D, H]`) with `>= 10 mm` wall/slat thickness to clear the 8 mm anti-wafer gate.
2. **Bedroom Layered Assembly (Frame + Mattress -> Fitted Sheet -> Draped Duvet -> Pillows -> Throw):**
   - Every bed frame + bare mattress exposes a flat exact mattress top height (`z = 510..580 mm` on floor beds; `z = 470 / 1430 mm` on bunk beds; `z = 1670 mm` on loft bed).
   - Four size-matched fitted sheets (`sheet_fitted_twin`, `sheet_fitted_full`, `sheet_fitted_queen`, `sheet_fitted_king`) and four size-matched overhanging draped duvets (`duvet_draped_twin`, `duvet_draped_full`, `duvet_draped_queen`, `duvet_draped_king`) snap directly onto bare mattresses (`mount_surface: "bed"`).
   - Eight standalone pillow types (flat/propped sleeping, king, Euro sham, square velvet throw, lumbar, cylindrical bolster, long body pillow) and folded/draped throw blankets drop onto mattress tops, sofas, or benches.
3. **Modular Kitchen Grid & Interior Dish Cavities:**
   - All lower base cabinets, sink bases, islands, stoves, and dishwashers standardize on **300 / 450 / 600 / 760 / 900 mm widths**, **600 mm base depth**, **100 mm toe kick**, and **900 mm countertop datum**.
   - All upper wall cabinets standardize on **450 / 600 / 760 / 900 mm widths** and **350 mm depth**, designed to mount at **z = 1350 mm** (450 mm backsplash clearance for countertop appliances from catalog `04`).
   - Standard upper cabinet clear shelf cavities are **`410/560/860 x 305 x 230 mm`** (3 tiers per 760 mm wall unit), and base cabinet lower cavities provide **`265 mm`** clear shelf heights so dinner plate stacks, bowls, mugs, and pre-arranged cabinet dish-set inserts fit cleanly inside with doors closed.
4. **Bookshelf & Display Clearances:**
   - Tall 5-tier oak bookshelf: five `852 x 300 x 345 mm` clear bays; low 3-tier pine bookcase: three `1052 x 305 x 305 mm` clear bays; 2x2 / 3x3 cube organizers: exact `342–344 mm` cubic bays (fits vertical hardcover rows and 12-inch vinyl crates); TV stands include `165 mm` clear console slots with rear cable cutouts.
5. **Window Treatment Width Matching:**
   - Blinds and curtains span residential window widths **`900 / 1200 / 1500 / 1800 / 2400 mm`** plus an exact C12 **`3000 mm`** bay (`blind_vertical_c12_3000`), covering both sideways-sliding vertical tracks (`axis='X'`) and up-and-down Venetian/roller/Roman/reed lifts (`axis='Z'`) plus hinged interior plantation shutters (`axis='Z'`).
6. **Valid `sand3d` 1.7.0 Materials Only:**
   - Every prompt uses strictly validated presets (`oak`, `walnut`, `pine`, `birch`, `steel`, `brushed_steel`, `chrome`, `aluminium`, `brass`, `copper`, `painted_metal`, `plastic`, `glossy_plastic`, `rubber`, `glass`, `ceramic`, `fabric`, `velvet`, `leather`, `marble`, `concrete`, `bark`, `leaf`, `moss`, `grass`, `rock`, `soil`, `sand`, `water`, `snow`, `foam`, `light`). Zero invalid presets.

## Room-Set Furnishing Recipes

| Room Role | Anchor Furniture | Secondary / Storage | Fixtures, Blinds & Plants |
|---|---|---|---|
| `living` | `sofa_*` or `sectional_*` + `coffee_table_*` + `rug_living_*` | `tv_stand_*` + `crt_tv_*` / `flatscreen_tv_*` + `bookshelf_*` + `end_table_*` + `armchair_*`/`recliner_*` | `floor_lamp_*`, `table_lamp_*`, `fireplace_mantel_*`, `blind_vertical_*`/`curtain_drape_*`, `plant_monstera_*`, `plant_fiddle_leaf_fig` |
| `bedroom` | `bed_*` + matching `sheet_fitted_*` + `duvet_draped_*` + `pillow_*` | 2x `nightstand_*` + `dresser_*` + `wardrobe_*`/`armoire_*` + `vanity_table_*` + `mirror_full_*` | `table_lamp_*`, `laundry_hamper_*`, `blind_roller_blackout_1200` / `curtain_drape_bedroom_1400`, `plant_snake_*` |
| `bathroom` | `toilet_*` + `vanity_bath_*` or `sink_pedestal_*` + `bathtub_*` / `shower_walkin_*` | `medicine_cabinet_*` + `linen_tower_bathroom_tall` / `linen_cabinet_over_toilet` | `towel_bar_*`, `tp_holder_*`, `bathmat_*`, `bathroom_scale_*`, `shower_caddy_*`, `plant_fern_boston_pedestal` |
| `kitchen` | Run of `kcab_base_*` + `kcab_upper_*` + `kitchen_sink_*` + `stove_*` + `fridge_*` | `kitchen_island_*` + `dishwasher_home_*` + `microwave_home_*` + `kcab_tall_pantry_600` + `bakers_rack_*` | `kitchen_bar_stool_*`, `range_hood_home_*`, `curtain_cafe_kitchen_1200`, `planter_window_box_herbs` |
| `dining` | `dining_table_*` + 4–8x `dining_chair_*` / `dining_bench_*` | `hutch_cabinet_*` or `sideboard_buffet_walnut` + `rug_living_*` | `blind_venetian_*` / `curtain_drape_*`, `plant_palm_parlor_basket`, `plant_bonsai_pine_tray` |
| `hallway` / `mudroom` | `hall_tree_mudroom_cabinet` or `shoe_bench_*` + `coat_rack_*` | `console_table_hall_drawers` + `mirror_wall_*` + `rug_hallway_runner` | `table_lamp_ceramic_drum`, `plant_snake_tall_ceramic`, `plant_stand_corner_3tier_oak` |

## 1. Living Room Sets (`58` items)

| ID | Dims `[W,D,H]` mm | Mount | Room Roles | Joints | Tris | Tier | Specification Summary |
|---|---|---|---|---|---:|---|---|
| `sofa_2seat_fabric` | `1560x840x840` | `floor` | `living`, `hallway`, `study` | — | 950 | `7b-auto` | Compact 2-seat fabric loveseat-scale sofa 1560x840x840mm, front at -Y, floor z=0 |
| `sofa_3seat_midcentury` | `2160x880x820` | `floor` | `living` | — | 1200 | `7b-auto` | Mid-century 3-seat sofa 2160x880x820mm, front at -Y, z=0 |
| `sofa_3seat_leather_chesterfield` | `2240x920x780` | `floor` | `living`, `study` | — | 1950 | `hero-gemini` | Classic rolled-arm 3-seat Chesterfield sofa 2240x920x780mm, front at -Y, z=0 |
| `sofa_sleeper_pullout` | `2020x920x860` | `floor` | `living`, `bedroom`, `basement` | `sleeper_drawer` | 1450 | `hero-gemini` | Pull-out sleeper sofa 2020x920x860mm, front at -Y, z=0 |
| `sectional_l_left_chaise` | `2600x1650x840` | `floor` | `living`, `basement` | — | 1600 | `7b-auto` | L-shaped sofa sectional with left-side (-X) chaise lounge 2600x1650x840mm, front at -Y, back at +Y, floor z=0 |
| `sectional_l_right_chaise` | `2600x1650x840` | `floor` | `living`, `basement` | — | 1600 | `7b-auto` | L-shaped sofa sectional with right-side (+X) chaise lounge 2600x1650x840mm, front at -Y, back at +Y, floor z=0 |
| `sectional_l_corner_5seat` | `2500x2500x850` | `floor` | `living`, `basement` | — | 2100 | `hero-gemini` | Symmetric 5-seat corner L-sectional sofa 2500x2500x850mm occupying +X/+Y corner (open seating facing -X/-Y), floor z=0 |
| `loveseat_roll_arm_fabric` | `1520x860x860` | `floor` | `living`, `bedroom`, `study` | — | 1050 | `7b-auto` | Traditional rolled-arm 2-seat loveseat 1520x860x860mm, front at -Y, z=0 |
| `loveseat_leather_compact` | `1440x800x800` | `floor` | `living`, `study`, `hallway` | — | 900 | `7b-auto` | Compact cognac leather apartment loveseat 1440x800x800mm, front at -Y, z=0 |
| `recliner_leather_plush` | `940x960x1020` | `floor` | `living`, `basement` | `recline_back`, `footrest_hinge` | 1650 | `hero-gemini` | Plush dark-brown leather living-room recliner 940x960x1020mm, front at -Y, z=0 |
| `recliner_fabric_rocker` | `880x920x1000` | `floor` | `living`, `nursery`, `bedroom` | `recline_back`, `footrest_hinge` | 1500 | `hero-gemini` | Cozy heather-grey fabric rocker recliner 880x920x1000mm, front at -Y, z=0 |
| `armchair_wingback_velvet` | `820x840x1060` | `floor` | `living`, `bedroom`, `study` | — | 1150 | `7b-auto` | High-back velvet wingback armchair 820x840x1060mm, front at -Y, z=0 |
| `armchair_club_leather` | `860x860x820` | `floor` | `living`, `study`, `basement` | — | 1000 | `7b-auto` | Chunky saddle-leather club armchair 860x860x820mm, front at -Y, z=0 |
| `armchair_barrel_tub` | `760x740x780` | `floor` | `living`, `bedroom`, `hallway` | — | 950 | `7b-auto` | Faceted semicircular barrel tub accent chair 760x740x780mm, front at -Y, z=0 |
| `armchair_rocking_pine` | `660x860x1040` | `floor` | `living`, `porch`, `nursery`, `bedroom` | — | 1150 | `7b-auto` | Classic slatted pine rocking chair 660x860x1040mm, front at -Y, z=0 |
| `beanbag_pear_fabric` | `860x860x880` | `floor` | `living`, `bedroom`, `basement` | — | 700 | `7b-auto` | Classic pear-shaped low-poly beanbag chair 860x860x880mm, floor z=0 |
| `beanbag_lounger_oversized` | `1180x1180x620` | `floor` | `living`, `basement`, `bedroom` | — | 780 | `7b-auto` | Oversized round crash-pad beanbag lounger 1180x1180x620mm, floor z=0 |
| `ottoman_storage_hinged` | `960x480x440` | `floor` | `living`, `bedroom`, `hallway` | `lid_hinge` | 850 | `7b-auto` | Rectangular upholstered storage ottoman 960x480x440mm, front at -Y, z=0 |
| `ottoman_tufted_leather` | `840x840x430` | `floor` | `living`, `study` | — | 760 | `7b-auto` | Square tufted leather cocktail ottoman 840x840x430mm, floor z=0 |
| `ottoman_pouf_round` | `540x540x380` | `floor` | `living`, `bedroom`, `nursery` | — | 520 | `7b-auto` | Chunky round knit-style floor pouf ottoman 540x540x380mm, floor z=0 |
| `coffee_table_oak_shelf` | `1200x620x440` | `floor` | `living`, `basement` | — | 560 | `7b-auto` | Solid oak coffee table with open lower magazine shelf 1200x620x440mm, floor z=0 |
| `coffee_table_glass_steel` | `1160x600x420` | `floor` | `living`, `study` | — | 520 | `7b-auto` | Modern glass-and-steel coffee table 1160x600x420mm, floor z=0 |
| `coffee_table_lift_top` | `1140x600x460` | `floor` | `living`, `basement` | `lift_top_hinge`, `drawer_side` | 1150 | `hero-gemini` | Lift-top storage coffee table 1140x600x460mm, front at -Y, floor z=0 |
| `coffee_table_drawer_farmhouse` | `1240x660x460` | `floor` | `living` | `drawer_l`, `drawer_r` | 1050 | `7b-auto` | Farmhouse two-drawer pine coffee table 1240x660x460mm, front at -Y, floor z=0 |
| `end_table_drawer_oak` | `520x520x580` | `floor` | `living`, `bedroom`, `study` | `drawer_top` | 720 | `7b-auto` | Square oak sofa end table with real sliding drawer and lower shelf 520x520x580mm, front at -Y, floor z=0 |
| `end_table_tripod_round` | `480x480x560` | `floor` | `living`, `bedroom`, `porch` | — | 440 | `7b-auto` | Round mid-century tripod side table 480x480x560mm, floor z=0 |
| `console_table_hall_drawers` | `1320x380x780` | `floor` | `living`, `hallway`, `dining` | `drawer_l`, `drawer_c`, `drawer_r` | 1080 | `7b-auto` | Narrow sofa-back / hallway console table with three drawers 1320x380x780mm, front at -Y, floor z=0 |
| `tv_stand_low_oak_doors` | `1500x460x520` | `floor` | `living`, `basement`, `bedroom` | `door_l`, `door_r` | 1050 | `7b-auto` | Low oak media console TV stand 1500x460x520mm, front at -Y, floor z=0, flat top z=520mm rated for CRT or flatscreen TVs |
| `media_console_credenza_wide` | `1860x480x580` | `floor` | `living`, `basement` | `door_l`, `door_r`, `drawer_top`, `drawer_bottom` | 1450 | `hero-gemini` | Wide mid-century walnut media credenza 1860x480x580mm, front at -Y, floor z=0, top surface z=580mm |
| `tv_stand_corner_glass_doors` | `1100x620x620` | `floor` | `living`, `bedroom` | `glass_door_l`, `glass_door_r` | 1100 | `7b-auto` | Angled corner TV stand with twin framed glass doors 1100x620x620mm, front at -Y, clipped 45-deg rear corners for room corner fit, fl... |
| `crt_tv_14in_portable` | `380x380x360` | `countertop` | `bedroom`, `kitchen`, `basement`, `living` | — | 620 | `7b-auto` | Chunky 14-inch portable retro CRT television 380x380x360mm, screen facing -Y, base z=0 for tabletop or TV-stand placement |
| `crt_tv_20in_classic` | `540x480x470` | `countertop` | `living`, `bedroom`, `basement` | — | 780 | `7b-auto` | Classic 20-inch black-bezel living-room CRT television 540x480x470mm, screen facing -Y, base z=0 |
| `crt_tv_27in_silver_flat` | `720x560x590` | `countertop` | `living`, `basement` | — | 920 | `7b-auto` | Heavy 27-inch late-90s/early-2000s silver-bezel flat-face CRT television 720x560x590mm, screen facing -Y, base z=0 |
| `flatscreen_tv_43in_stand` | `970x220x620` | `countertop` | `living`, `bedroom`, `basement` | — | 420 | `7b-auto` | 43-inch modern flatscreen television on twin V-feet stand 970x220x620mm, screen facing -Y, base z=0 |
| `flatscreen_tv_65in_wallmount` | `1450x90x840` | `wall` | `living`, `basement`, `bedroom` | — | 440 | `7b-auto` | 65-inch wall-mounted flatscreen television with steel VESA wall bracket 1450x90x840mm, back mount face at +Y, screen facing -Y |
| `bookshelf_tall_5tier_oak` | `900x340x1960` | `floor` | `living`, `study`, `bedroom`, `hallway` | — | 620 | `7b-auto` | Tall 5-tier open oak bookshelf 900x340x1960mm, front open at -Y, floor z=0 |
| `bookshelf_low_3tier_pine` | `1100x340x1080` | `floor` | `living`, `bedroom`, `nursery`, `hallway` | — | 520 | `7b-auto` | Low horizontal 3-tier open pine bookcase 1100x340x1080mm, front open at -Y, floor z=0 |
| `bookshelf_corner_5tier_walnut` | `620x620x1840` | `floor` | `living`, `study`, `bedroom` | — | 660 | `7b-auto` | Tall 5-tier open triangular corner bookshelf 620x620x1840mm, back perpendicular walls at +X/+Y, open diagonal face toward -X/-Y, flo... |
| `bookshelf_cube_2x2_birch` | `780x380x780` | `floor` | `living`, `bedroom`, `nursery`, `study` | — | 440 | `7b-auto` | Modular 2x2 open cube organizer bookshelf 780x380x780mm, open front-and-back at -Y/+Y, floor z=0 |
| `bookshelf_cube_3x3_birch` | `1140x380x1140` | `floor` | `living`, `bedroom`, `study`, `basement` | — | 580 | `7b-auto` | Modular 3x3 open cube organizer bookshelf 1140x380x1140mm, open front at -Y with 14mm backer board, floor z=0 |
| `bookshelf_glass_barrister_walnut` | `960x380x1920` | `floor` | `living`, `study` | `glass_door_l`, `glass_door_r` | 1280 | `hero-gemini` | Tall walnut bookcase with twin mullioned glass doors 960x380x1920mm, front at -Y, floor z=0 |
| `floor_lamp_arc_brass` | `420x1020x1940` | `floor` | `living`, `study`, `bedroom` | — | 780 | `7b-auto` | Mid-century arching floor lamp 420x1020x1940mm, overhanging shade toward -Y, floor z=0 |
| `floor_lamp_torchiere_steel` | `320x320x1820` | `floor` | `living`, `bedroom`, `basement`, `study` | — | 520 | `7b-auto` | Classic standing torchiere uplight floor lamp 320x320x1820mm, floor z=0 |
| `floor_lamp_tripod_oak` | `560x560x1580` | `floor` | `living`, `bedroom`, `study` | — | 620 | `7b-auto` | Scandinavian oak tripod floor lamp 560x560x1580mm, floor z=0 |
| `table_lamp_ceramic_drum` | `320x320x560` | `countertop` | `living`, `bedroom`, `hallway` | — | 520 | `7b-auto` | Glazed ceramic table lamp with fabric drum shade 320x320x560mm, base z=0 for end table or bedside surface |
| `table_lamp_banker_brass` | `270x210x390` | `countertop` | `study`, `living`, `bedroom` | `shade_tilt` | 580 | `7b-auto` | Classic green-glass banker's table lamp 270x210x390mm, front at -Y, base z=0 |
| `rug_living_large_rect` | `2400x1700x14` | `floor` | `living`, `dining`, `bedroom` | — | 160 | `7b-auto` | Large rectangular woven living-room area rug 2400x1700x14mm, floor z=0 |
| `rug_living_medium_geometric` | `1800x1200x14` | `floor` | `living`, `bedroom`, `study` | — | 140 | `7b-auto` | Medium mid-century geometric living-room rug 1800x1200x14mm, floor z=0 |
| `rug_round_braided` | `1500x1500x16` | `floor` | `living`, `bedroom`, `dining`, `porch` | — | 240 | `7b-auto` | Round farmhouse concentric braided rug 1500x1500x16mm, floor z=0 |
| `rug_hallway_runner` | `2200x760x14` | `floor` | `hallway`, `living`, `kitchen`, `bedroom` | — | 160 | `7b-auto` | Long hallway woven runner rug 2200x760x14mm, floor z=0 |
| `fireplace_mantel_classic_hearth` | `1640x560x1340` | `floor` | `living`, `dining`, `study` | — | 1350 | `hero-gemini` | Classic architectural living-room fireplace mantel surround 1640x560x1340mm, front at -Y, wall back at +Y, floor z=0 |
| `fireplace_mantel_modern_concrete` | `1800x480x1220` | `floor` | `living`, `study` | — | 920 | `7b-auto` | Modern architectural poured-concrete fireplace hearth and floating walnut mantel 1800x480x1220mm, front at -Y, floor z=0 |
| `fireplace_stove_cast_steel` | `680x580x1480` | `floor` | `living`, `basement`, `porch` | `firebox_door` | 1250 | `hero-gemini` | Freestanding cast-steel parlor stove with hinged glass firebox door and vertical flue pipe 680x580x1480mm, front at -Y, floor z=0 |
| `coat_rack_standing_tree` | `480x480x1780` | `floor` | `hallway`, `living`, `bedroom`, `mudroom` | — | 640 | `7b-auto` | Freestanding turned oak coat rack tree 480x480x1780mm, floor z=0 |
| `coat_rack_wall_5hook_shelf` | `840x180x240` | `wall` | `hallway`, `mudroom`, `living`, `bedroom` | — | 420 | `7b-auto` | Wall-mounted 5-hook entryway coat rail with upper display ledge 840x180x240mm, back mount face at +Y, front at -Y |
| `shoe_bench_slatted_oak` | `1040x360x480` | `floor` | `hallway`, `mudroom`, `living`, `porch` | — | 620 | `7b-auto` | Slatted oak entryway shoe bench with two open shoe racks 1040x360x480mm, front at -Y, floor z=0 |
| `shoe_bench_storage_hinged` | `1100x420x500` | `floor` | `hallway`, `mudroom`, `bedroom`, `living` | `seat_lid_hinge` | 880 | `7b-auto` | Entryway storage bench with lift-up cushioned seat lid and lower shoe cubbies 1100x420x500mm, front at -Y, floor z=0 |
| `hall_tree_mudroom_cabinet` | `1160x440x1980` | `floor` | `hallway`, `mudroom`, `living` | `bench_drawer_l`, `bench_drawer_r`, `upper_door_l`, `upper_door_r` | 1650 | `hero-gemini` | Full-height entryway hall tree with coat hooks, bench drawers, and upper cabinets 1160x440x1980mm, front at -Y, floor z=0 |

## 2. Bedroom Sets (Frames, Separate Bedding, Pillows & Casegoods) (`52` items)

| ID | Dims `[W,D,H]` mm | Mount | Room Roles | Joints | Tris | Tier | Specification Summary |
|---|---|---|---|---|---:|---|---|
| `bed_twin_pine_slat` | `1080x2000x960` | `floor` | `bedroom`, `nursery` | — | 780 | `7b-auto` | Twin pine slat-headboard bed with bare mattress 1080x2000x960mm, headboard at +Y, foot at -Y, floor z=0 |
| `bed_twin_storage_drawers` | `1080x2020x920` | `floor` | `bedroom`, `nursery` | `under_drawer_1`, `under_drawer_2`, `under_drawer_3` | 1220 | `7b-auto` | Twin captain's storage bed with three side sliding drawers and bare mattress 1080x2020x920mm, headboard at +Y, drawers open toward -... |
| `bed_full_oak_platform` | `1460x2020x980` | `floor` | `bedroom` | — | 760 | `7b-auto` | Full/double oak platform bed with bare mattress 1460x2020x980mm, headboard at +Y, floor z=0 |
| `bed_queen_walnut_midcentury` | `1620x2140x1020` | `floor` | `bedroom` | — | 820 | `7b-auto` | Mid-century queen walnut platform bed with bare mattress 1620x2140x1020mm, headboard at +Y, floor z=0 |
| `bed_queen_four_poster` | `1640x2160x2060` | `floor` | `bedroom` | — | 1180 | `7b-auto` | Queen four-poster canopy frame bed with bare mattress 1640x2160x2060mm, headboard at +Y, floor z=0 |
| `bed_king_low_platform` | `2060x2180x960` | `floor` | `bedroom` | — | 920 | `7b-auto` | King-size low architectural platform bed with bare mattress 2060x2180x960mm, headboard at +Y, floor z=0 |
| `bed_king_headboard_storage` | `2080x2260x1140` | `floor` | `bedroom` | `headboard_door_l`, `headboard_door_r` | 1450 | `hero-gemini` | King oak bookcase-headboard bed with bare mattress 2080x2260x1140mm, headboard at +Y, floor z=0 |
| `bed_bunk_twin_pine` | `1120x2040x1780` | `floor` | `bedroom`, `nursery`, `basement` | — | 1320 | `7b-auto` | Twin-over-twin solid pine bunk bed with integrated ladder, upper guardrails, and two bare mattresses 1120x2040x1780mm, ladder on -X... |
| `bed_loft_twin_desk_bay` | `1140x2060x1980` | `floor` | `bedroom`, `study` | — | 1240 | `7b-auto` | Twin high-clearance loft bed with open under-bed desk cavity and bare top mattress 1140x2060x1980mm, ladder at -Y foot, floor z=0 |
| `bed_daybed_trundle_oak` | `2040x1080x880` | `floor` | `bedroom`, `study`, `living` | `trundle_slide` | 1180 | `7b-auto` | Twin daybed sofa-bed with real pull-out lower trundle bed 2040x1080x880mm, open long front at -Y, floor z=0 |
| `pillow_standard_flat` | `660x480x140` | `bed` | `bedroom`, `nursery` | — | 280 | `7b-auto` | Separate standard sleeping pillow lying flat on mattress 660x480x140mm, base z=0 |
| `pillow_standard_propped` | `660x260x450` | `bed` | `bedroom` | — | 300 | `7b-auto` | Separate standard sleeping pillow propped upright at 68 degrees against a headboard 660x260x450mm, back lean at +Y, base z=0 |
| `pillow_king_sleeping` | `900x500x150` | `bed` | `bedroom` | — | 300 | `7b-auto` | Separate king-size wide sleeping pillow lying flat 900x500x150mm, base z=0 |
| `pillow_throw_square_velvet` | `440x180x420` | `bed` | `living`, `bedroom`, `study` | — | 280 | `7b-auto` | Separate decorative square velvet throw pillow 440x180x420mm, slightly tilted upright, base z=0 for beds, sofas, or armchairs |
| `pillow_throw_lumbar` | `520x160x300` | `bed` | `living`, `bedroom` | — | 260 | `7b-auto` | Separate rectangular lumbar accent throw pillow 520x160x300mm, upright base at z=0 |
| `pillow_bolster_cylindrical` | `620x190x190` | `bed` | `bedroom`, `living` | — | 320 | `7b-auto` | Separate cylindrical neck-roll bolster pillow 620x190x190mm, axis along X, resting flat at z=0 |
| `pillow_body_long` | `1320x440x180` | `bed` | `bedroom` | — | 360 | `7b-auto` | Separate full-length hugging body pillow 1320x440x180mm, resting flat at z=0 |
| `sheet_fitted_twin` | `1020x1930x220` | `bed` | `bedroom`, `nursery` | — | 320 | `7b-auto` | Separate fitted sheet shell sized to wrap a twin mattress (990x1900x200mm), outer dims 1020x1930x220mm, skirt rim resting at z=0 |
| `sheet_fitted_full` | `1400x1930x240` | `bed` | `bedroom` | — | 330 | `7b-auto` | Separate fitted sheet shell sized to wrap a full mattress (1370x1900x225mm), outer dims 1400x1930x240mm, skirt rim resting at z=0 |
| `sheet_fitted_queen` | `1550x2060x250` | `bed` | `bedroom` | — | 340 | `7b-auto` | Separate fitted sheet shell sized to wrap a queen mattress (1520x2030x235mm), outer dims 1550x2060x250mm, skirt rim at z=0 |
| `sheet_fitted_king` | `1960x2060x270` | `bed` | `bedroom` | — | 340 | `7b-auto` | Separate fitted sheet shell sized to wrap a king mattress (1930x2030x255mm), outer dims 1960x2060x270mm, skirt rim at z=0 |
| `duvet_draped_twin` | `1160x1560x320` | `bed` | `bedroom`, `nursery` | — | 760 | `hero-gemini` | Separate draped quilted comforter/duvet for a twin bed 1160x1560x320mm, folded back at +Y head end to expose pillows/sheets, lower s... |
| `duvet_draped_full` | `1560x1600x340` | `bed` | `bedroom` | — | 820 | `hero-gemini` | Separate draped puffy comforter/duvet for a full bed 1560x1600x340mm, turned-down head edge at +Y, skirt hangs to z=0 |
| `duvet_draped_queen` | `1720x1700x360` | `bed` | `bedroom` | — | 860 | `hero-gemini` | Separate draped puffy duvet comforter for a queen bed 1720x1700x360mm, folded-back cuff at +Y, side drape skirts reach z=0 |
| `duvet_draped_king` | `2140x1740x380` | `bed` | `bedroom` | — | 920 | `hero-gemini` | Separate luxury king-size draped duvet comforter 2140x1740x380mm, folded-back cuff at +Y, overhanging side/foot skirts to z=0 |
| `blanket_throw_folded` | `520x380x110` | `bed` | `bedroom`, `living`, `hallway` | — | 320 | `7b-auto` | Separate neatly folded knit throw blanket stack 520x380x110mm, base z=0 for foot of bed, ottoman, or linen shelf |
| `blanket_throw_draped_runner` | `1680x560x260` | `bed` | `bedroom`, `living` | — | 460 | `7b-auto` | Separate draped bed-foot throw blanket runner 1680x560x260mm, base edges at z=0, arch top z=225..260mm |
| `sleeping_bag_rolled` | `480x240x240` | `floor` | `bedroom`, `basement`, `porch`, `hallway` | — | 420 | `7b-auto` | Separate rolled camping/sleepover sleeping bag 480x240x240mm, axis along X, resting on floor/shelf at z=0 |
| `nightstand_1drawer_shelf_oak` | `520x440x600` | `floor` | `bedroom` | `drawer_top` | 720 | `7b-auto` | Oak bedside nightstand with 1 real sliding drawer and open lower book cubby 520x440x600mm, front at -Y, floor z=0, top lamp surface... |
| `nightstand_2drawer_walnut` | `560x450x620` | `floor` | `bedroom` | `drawer_top`, `drawer_bottom` | 880 | `7b-auto` | Mid-century two-drawer walnut nightstand 560x450x620mm, front at -Y, floor z=0, top surface z=620mm |
| `nightstand_floating_wall` | `480x360x240` | `wall` | `bedroom` | `drawer_slide` | 540 | `7b-auto` | Minimalist floating wall-mount birch nightstand with 1 real sliding drawer 480x360x240mm, wall back at +Y, front at -Y |
| `nightstand_cabinet_door_drawer` | `540x460x660` | `floor` | `bedroom`, `living` | `drawer_top`, `cabinet_door` | 940 | `7b-auto` | Bedside cabinet nightstand with top sliding drawer and lower hinged door 540x460x660mm, front at -Y, floor z=0, top z=660mm |
| `dresser_4drawer_tallboy_oak` | `860x480x1140` | `floor` | `bedroom` | `drawer_1`, `drawer_2`, `drawer_3`, `drawer_4` | 1240 | `7b-auto` | Four-drawer oak tallboy chest of drawers 860x480x1140mm, front at -Y, floor z=0, top surface z=1140mm |
| `dresser_5drawer_narrow_walnut` | `640x460x1280` | `floor` | `bedroom`, `hallway` | `drawer_1`, `drawer_2`, `drawer_3`, `drawer_4`, `drawer_5` | 1380 | `hero-gemini` | Narrow five-drawer vertical walnut lingerie/bedroom chest 640x460x1280mm, front at -Y, floor z=0, top z=1280mm |
| `dresser_6drawer_double_wide` | `1520x500x860` | `floor` | `bedroom` | `drawer_l1`, `drawer_l2`, `drawer_l3`, `drawer_r1`, `drawer_r2`, `drawer_r3` | 1680 | `hero-gemini` | Six-drawer wide double bedroom dresser 1520x500x860mm, front at -Y, floor z=0, wide top surface z=860mm for mirror/lamp/TV |
| `dresser_3drawer_low_nursery` | `1000x480x840` | `floor` | `bedroom`, `nursery` | `drawer_1`, `drawer_2`, `drawer_3` | 1060 | `7b-auto` | Low three-drawer birch nursery/bedroom dresser 1000x480x840mm, front at -Y, floor z=0, top z=840mm |
| `chest_blanket_hope_pine` | `1120x480x520` | `floor` | `bedroom`, `living`, `hallway` | `chest_lid` | 740 | `7b-auto` | Foot-of-bed solid pine blanket hope chest with hinged lid 1120x480x520mm, front at -Y, floor z=0 |
| `wardrobe_single_oak` | `640x580x1980` | `floor` | `bedroom`, `hallway` | `door_main` | 980 | `7b-auto` | Single-door narrow oak bedroom wardrobe 640x580x1980mm, front at -Y, floor z=0 |
| `wardrobe_double_pine` | `1120x580x2000` | `floor` | `bedroom` | `door_l`, `door_r` | 1220 | `7b-auto` | Classic double-door pine wardrobe 1120x580x2000mm, front at -Y, floor z=0 |
| `wardrobe_double_drawers` | `1160x600x2060` | `floor` | `bedroom` | `door_l`, `door_r`, `drawer_top`, `drawer_bottom` | 1580 | `hero-gemini` | Double-door wardrobe with two bottom sliding drawers 1160x600x2060mm, front at -Y, floor z=0 |
| `wardrobe_sliding_modern` | `1600x620x2100` | `floor` | `bedroom` | `door_slide_l`, `door_slide_r` | 1350 | `7b-auto` | Modern wide sliding-door bedroom wardrobe 1600x620x2100mm, front at -Y, floor z=0 |
| `armoire_walnut_classic` | `1080x560x1960` | `floor` | `bedroom`, `living` | `door_l`, `door_r`, `drawer_bottom` | 1520 | `hero-gemini` | Heirloom walnut armoire cabinet with stepped crown, twin doors, and base drawer 1080x560x1960mm, front at -Y, floor z=0 |
| `wardrobe_corner_single` | `900x900x2000` | `floor` | `bedroom` | `door_corner` | 1150 | `hero-gemini` | Pentagonal corner bedroom wardrobe 900x900x2000mm, perpendicular back walls along +X/+Y, angled 45-deg front opening facing -X/-Y, f... |
| `vanity_table_mirror_drawers` | `1080x480x1360` | `floor` | `bedroom` | `drawer_l`, `drawer_c`, `drawer_r`, `mirror_tilt` | 1480 | `hero-gemini` | Bedroom dressing vanity table with three drawers and tilting oval mirror 1080x480x1360mm, front at -Y, floor z=0 |
| `vanity_desk_fliptop_oak` | `920x460x760` | `floor` | `bedroom`, `study` | `lid_mirror`, `drawer_r` | 1020 | `7b-auto` | Compact flip-top oak vanity desk 920x460x760mm, front at -Y, floor z=0 |
| `vanity_stool_velvet` | `440x340x460` | `floor` | `bedroom`, `bathroom` | — | 440 | `7b-auto` | Upholstered bedroom vanity stool 440x340x460mm, floor z=0, sized to tuck neatly under vanity_table_mirror_drawers |
| `mirror_wall_rect_oak` | `660x38x920` | `wall` | `bedroom`, `hallway`, `living`, `bathroom` | — | 240 | `7b-auto` | Framed rectangular oak wall mirror 660x38x920mm, back flush at +Y, reflective face at -Y |
| `mirror_wall_arched_brass` | `600x36x980` | `wall` | `bedroom`, `hallway`, `living`, `bathroom` | — | 420 | `7b-auto` | Arched-top brass-framed wall mirror 600x36x980mm, back at +Y, mirror face at -Y |
| `mirror_full_cheval_tilt` | `580x460x1620` | `floor` | `bedroom`, `hallway` | `mirror_tilt` | 680 | `7b-auto` | Freestanding full-length cheval dressing mirror with real tilt pivot 580x460x1620mm, reflective face toward -Y, floor z=0 |
| `mirror_full_leaning_oak` | `660x260x1740` | `floor` | `bedroom`, `hallway`, `living` | — | 420 | `7b-auto` | Full-length wall-leaning oak floor mirror angled back at 8 degrees 660x260x1740mm, reflective face toward -Y, resting base at z=0 |
| `laundry_hamper_slatted_hinged` | `480x360x640` | `floor` | `bedroom`, `bathroom`, `laundry` | `lid_hinge` | 760 | `7b-auto` | Slatted pine bedroom laundry hamper with hinged lid 480x360x640mm, front at -Y, floor z=0 |
| `laundry_hamper_dual_sorter` | `660x380x660` | `floor` | `bedroom`, `bathroom`, `laundry` | `lid_l`, `lid_r` | 860 | `7b-auto` | Dual-compartment laundry sorter hamper with split hinged lids 660x380x660mm, front at -Y, floor z=0 |

## 3. Whole Bathroom Sets (`44` items)

| ID | Dims `[W,D,H]` mm | Mount | Room Roles | Joints | Tris | Tier | Specification Summary |
|---|---|---|---|---|---:|---|---|
| `toilet_two_piece_classic` | `440x700x780` | `floor` | `bathroom` | `seat_hinge`, `lid_hinge` | 1250 | `hero-gemini` | Classic two-piece white ceramic residential toilet 440x700x780mm, bowl front at -Y, cistern back at +Y, floor z=0 |
| `toilet_one_piece_modern` | `400x680x690` | `floor` | `bathroom` | `seat_hinge`, `lid_hinge` | 1200 | `hero-gemini` | Modern skirted one-piece low-profile ceramic toilet 400x680x690mm, bowl front at -Y, back flush at +Y, floor z=0 |
| `toilet_wall_hung_compact` | `380x560x420` | `wall` | `bathroom` | `seat_hinge`, `lid_hinge` | 980 | `hero-gemini` | Wall-hung compact ceramic toilet bowl with concealed-tank flush plate 380x560x420mm, wall mount face at +Y, front at -Y |
| `toilet_vintage_high_tank` | `480x680x1980` | `floor` | `bathroom` | `seat_hinge`, `lid_hinge` | 1480 | `hero-gemini` | Vintage Victorian high-tank pull-chain toilet 480x680x1980mm, front at -Y, wall back at +Y, floor z=0 |
| `sink_pedestal_classic_ceramic` | `600x480x860` | `floor` | `bathroom` | — | 860 | `7b-auto` | Classic fluted white ceramic pedestal bathroom sink 600x480x860mm, front at -Y, wall back at +Y, floor z=0 |
| `sink_pedestal_corner_compact` | `480x480x850` | `floor` | `bathroom` | — | 760 | `7b-auto` | Compact corner ceramic pedestal sink for half-bath powder rooms 480x480x850mm, perpendicular wall backs at +X/+Y, curved front facin... |
| `sink_pedestal_square_modern` | `560x460x860` | `floor` | `bathroom` | — | 680 | `7b-auto` | Modern architectural square-column ceramic pedestal sink 560x460x860mm, front at -Y, wall back at +Y, floor z=0 |
| `vanity_bath_single_600` | `620x480x920` | `floor` | `bathroom` | `door_l`, `door_r` | 1060 | `7b-auto` | Compact 600mm single-sink bathroom vanity cabinet with real hinged doors 620x480x920mm, front at -Y, floor z=0 |
| `vanity_bath_oak_900_drawers` | `920x500x940` | `floor` | `bathroom` | `door_l`, `door_r`, `drawer_top`, `drawer_bottom` | 1460 | `hero-gemini` | 900mm warm oak bathroom vanity with sink, twin hinged doors, and two side drawers 920x500x940mm, front at -Y, floor z=0 |
| `vanity_bath_double_1500` | `1520x540x940` | `floor` | `bathroom` | `door_l1`, `door_l2`, `door_r1`, `door_r2`, `drawer_c1`, `drawer_c2` | 1880 | `hero-gemini` | Master bathroom 1500mm double-sink marble-top vanity 1520x540x940mm, front at -Y, floor z=0 |
| `vanity_bath_floating_800` | `800x480x620` | `wall` | `bathroom` | `drawer_top`, `drawer_bottom` | 1080 | `7b-auto` | Modern floating wall-mount 800mm walnut bathroom vanity 800x480x620mm, wall mount face at +Y, front at -Y |
| `bathtub_clawfoot_freestanding` | `1680x760x680` | `floor` | `bathroom` | — | 1850 | `hero-gemini` | Freestanding vintage cast-steel clawfoot roll-top bathtub 1680x760x680mm, long front at -Y, floor z=0 |
| `bathtub_soaking_oval_modern` | `1720x800x600` | `floor` | `bathroom` | — | 1480 | `hero-gemini` | Freestanding modern oval deep soaking bathtub 1720x800x600mm, floor z=0 |
| `bathtub_alcove_1500` | `1520x760x560` | `floor` | `bathroom` | — | 980 | `7b-auto` | Standard 1520mm residential 3-wall alcove bathtub with front apron 1520x760x560mm, front apron at -Y, back/side walls at +Y/+/-X, fl... |
| `bathtub_alcove_shower_combo_1700` | `1700x780x2120` | `floor` | `bathroom` | `shower_curtain_slide` | 1520 | `hero-gemini` | Complete 1700mm alcove tub-and-shower surround enclosure with sliding curtain 1700x780x2120mm, open front at -Y, floor z=0 |
| `shower_walkin_corner_900_hinged` | `920x920x2140` | `floor` | `bathroom` | `shower_door` | 1240 | `7b-auto` | 900x900mm corner square walk-in glass shower enclosure with real hinged pivot door 920x920x2140mm, wall backs along +X/+Y, door at -... |
| `shower_walkin_rect_1200_sliding` | `1220x920x2140` | `floor` | `bathroom` | `shower_door_slide` | 1280 | `7b-auto` | 1200x900mm rectangular walk-in glass shower with real sliding barn-roller glass door 1220x920x2140mm, front at -Y, floor z=0 |
| `shower_walkin_bypass_1500` | `1520x920x2140` | `floor` | `bathroom` | `door_slide_l`, `door_slide_r` | 1440 | `hero-gemini` | 1500x900mm wide tub-replacement walk-in shower with twin bypass sliding glass doors 1520x920x2140mm, front at -Y, floor z=0 |
| `shower_walkin_open_screen` | `1500x920x2120` | `floor` | `bathroom` | — | 920 | `7b-auto` | Open-aperture doorless curbless walk-in shower with fixed glass splash screen 1500x920x2120mm, open 680mm walk-in entry on right fro... |
| `medicine_cabinet_single_mirror` | `480x150x680` | `wall` | `bathroom` | `mirror_door` | 680 | `7b-auto` | Single-door wall-mount mirrored medicine cabinet 480x150x680mm, wall back at +Y, front mirror at -Y |
| `medicine_cabinet_double_mirror` | `840x150x720` | `wall` | `bathroom` | `mirror_door_l`, `mirror_door_r` | 860 | `7b-auto` | Wide double-door mirrored bathroom medicine cabinet 840x150x720mm, wall back at +Y, mirror fronts at -Y |
| `medicine_cabinet_triview` | `1080x160x740` | `wall` | `bathroom` | `mirror_door_l`, `mirror_door_c`, `mirror_door_r` | 1060 | `hero-gemini` | Tri-view three-door mirrored bathroom medicine cabinet 1080x160x740mm, wall back at +Y, front at -Y |
| `medicine_cabinet_oak_frame` | `560x160x760` | `wall` | `bathroom` | `mirror_door` | 760 | `7b-auto` | Warm oak framed mirrored medicine cabinet with bottom open towel/soap ledge 560x160x760mm, wall back at +Y, front at -Y |
| `towel_bar_chrome_600` | `640x85x70` | `wall` | `bathroom` | — | 280 | `7b-auto` | Wall-mounted 600mm chrome bathroom towel bar fixture 640x85x70mm (empty bar so separate bath towels hang cleanly), wall back at +Y |
| `towel_bar_double_with_towel` | `660x140x560` | `wall` | `bathroom` | — | 540 | `7b-auto` | Double-rail wall-mount brushed_steel towel bar holding a neatly draped bath towel 660x140x560mm, wall back at +Y, front at -Y |
| `towel_rack_heated_ladder` | `560x110x1180` | `wall` | `bathroom` | — | 760 | `7b-auto` | Wall-mounted heated chrome ladder towel warmer rack 560x110x1180mm, wall back at +Y, front at -Y |
| `towel_ring_brass_hand` | `180x75x220` | `wall` | `bathroom` | — | 320 | `7b-auto` | Wall-mounted brass bathroom hand-towel ring 180x75x220mm, wall back at +Y, front at -Y |
| `towel_stand_freestanding_oak` | `620x280x940` | `floor` | `bathroom`, `bedroom` | — | 520 | `7b-auto` | Freestanding 3-bar stepped oak bathroom towel stand 620x280x940mm, floor z=0 |
| `tp_holder_wall_chrome` | `175x115x130` | `wall` | `bathroom` | — | 340 | `7b-auto` | Wall-mounted chrome toilet paper holder with full paper roll 175x115x130mm, wall back at +Y, front at -Y |
| `tp_holder_stand_reserve` | `200x200x660` | `floor` | `bathroom` | — | 460 | `7b-auto` | Freestanding weighted brushed_steel toilet paper dispenser and reserve stand 200x200x660mm, floor z=0 |
| `bathmat_plush_rect` | `780x500x22` | `floor` | `bathroom` | — | 200 | `7b-auto` | Plush ribbed cotton rectangular bathmat 780x500x22mm, floor z=0 |
| `bathmat_contour_u_toilet` | `560x520x22` | `floor` | `bathroom` | — | 260 | `7b-auto` | U-shaped toilet-base contour bathmat 560x520x22mm, open U-notch facing +Y to hug a toilet pedestal, floor z=0 |
| `bathmat_duckboard_oak` | `720x460x32` | `floor` | `bathroom` | — | 320 | `7b-auto` | Slatted spa-style oak duckboard shower bathmat 720x460x32mm, floor z=0 |
| `bathroom_scale_analog_dial` | `310x310x56` | `floor` | `bathroom`, `bedroom` | — | 360 | `7b-auto` | Classic retro mechanical analog dial bathroom weight scale 310x310x56mm, dial window at +Y top edge, floor z=0 |
| `bathroom_scale_digital_glass` | `300x300x28` | `floor` | `bathroom`, `bedroom` | — | 240 | `7b-auto` | Slim tempered-glass digital bathroom scale 300x300x28mm, readout at +Y top edge, floor z=0 |
| `linen_tower_bathroom_tall` | `420x360x1840` | `floor` | `bathroom`, `hallway`, `laundry` | `door_upper`, `drawer_mid`, `door_lower` | 1160 | `7b-auto` | Tall narrow bathroom linen tower cabinet 420x360x1840mm, front at -Y, floor z=0 |
| `linen_cabinet_over_toilet` | `660x260x1740` | `floor` | `bathroom` | `door_l`, `door_r` | 980 | `7b-auto` | Over-the-toilet etagere space-saver bathroom cabinet 660x260x1740mm, front at -Y, floor z=0 |
| `shower_caddy_hanging_wire` | `280x130x560` | `wall` | `bathroom` | — | 520 | `7b-auto` | Hanging over-showerhead chrome wire shower caddy 280x130x560mm, back against +Y shower wall, front at -Y |
| `shower_caddy_corner_pole` | `280x280x2100` | `floor` | `bathroom` | — | 660 | `7b-auto` | Corner floor-to-ceiling 3-tier tension-pole shower caddy 280x280x2100mm, corner backs along +X/+Y, floor z=0 |
| `bath_stool_slatted_oak` | `480x320x450` | `floor` | `bathroom` | — | 480 | `7b-auto` | Waterproof slatted oak spa shower bench stool with lower shelf 480x320x450mm, floor z=0 |
| `bath_wastebasket_pedal` | `220x260x320` | `floor` | `bathroom`, `study`, `bedroom` | `lid_hinge` | 440 | `7b-auto` | Small cylindrical brushed_steel bathroom step-pedal wastebasket 220x260x320mm, foot pedal at -Y front, floor z=0 |
| `toilet_brush_caddy_ceramic` | `130x130x410` | `floor` | `bathroom` | — | 320 | `7b-auto` | Ceramic bathroom toilet brush holder and brush handle 130x130x410mm, floor z=0 |
| `bathroom_wall_shelf_glass_rail` | `560x145x75` | `wall` | `bathroom` | — | 280 | `7b-auto` | Wall-mounted bathroom glass toiletries shelf with chrome guard rail 560x145x75mm, wall back at +Y, front at -Y |
| `bathroom_robe_hook_double` | `100x75x90` | `wall` | `bathroom`, `bedroom` | — | 200 | `7b-auto` | Wall-mounted brushed_steel double bathrobe hook 100x75x90mm, wall back at +Y, hooks projecting toward -Y |

## 4. Kitchen & Dining Sets (`53` items)

| ID | Dims `[W,D,H]` mm | Mount | Room Roles | Joints | Tris | Tier | Specification Summary |
|---|---|---|---|---|---:|---|---|
| `kcab_base_300_spice_door` | `300x600x900` | `floor` | `kitchen` | `door_main` | 760 | `7b-auto` | Modular 300mm narrow lower kitchen base cabinet with hinged door 300x600x900mm, front at -Y, floor z=0, standard countertop datum z=... |
| `kcab_base_450_door_drawer` | `450x600x900` | `floor` | `kitchen` | `drawer_top`, `door_main` | 940 | `7b-auto` | Modular 450mm lower kitchen base cabinet with top sliding drawer and lower hinged door 450x600x900mm, front at -Y, floor z=0, counte... |
| `kcab_base_600_door_drawer` | `600x600x900` | `floor` | `kitchen` | `drawer_top`, `door_main` | 980 | `7b-auto` | Standard modular 600mm lower kitchen base cabinet with top drawer and hinged door 600x600x900mm, front at -Y, floor z=0, counter top... |
| `kcab_base_600_3drawer` | `600x600x900` | `floor` | `kitchen` | `drawer_1`, `drawer_2`, `drawer_3` | 1120 | `7b-auto` | Modular 600mm 3-drawer kitchen pot-and-utensil base cabinet 600x600x900mm, front at -Y, floor z=0, counter top z=900mm |
| `kcab_base_900_double` | `900x600x900` | `floor` | `kitchen` | `drawer_l`, `drawer_r`, `door_l`, `door_r` | 1340 | `7b-auto` | Wide modular 900mm double-door kitchen base cabinet with twin top drawers 900x600x900mm, front at -Y, floor z=0, counter top z=900mm |
| `kcab_base_900_sink_tilt` | `900x600x900` | `floor` | `kitchen` | `sponge_tray_tilt`, `door_l`, `door_r` | 1240 | `hero-gemini` | Modular 900mm kitchen sink-base cabinet with real tilt-out sponge tray and countertop cutout 900x600x900mm, front at -Y, floor z=0,... |
| `kcab_base_corner_900_l` | `900x900x900` | `floor` | `kitchen` | `door_l`, `door_r` | 1260 | `hero-gemini` | Modular 900x900mm L-corner kitchen base cabinet with lazy-susan carousel shelf and hinged doors 900x900x900mm, perpendicular wall ba... |
| `kcab_tall_pantry_600` | `600x600x2100` | `floor` | `kitchen`, `laundry` | `door_upper`, `door_lower` | 1180 | `7b-auto` | Full-height modular 600mm tall kitchen pantry cupboard 600x600x2100mm, front at -Y, floor z=0 |
| `kcab_base_end_open_shelf` | `300x600x900` | `floor` | `kitchen` | — | 480 | `7b-auto` | Modular 300mm open-aperture kitchen base end-cap cookbook shelf unit 300x600x900mm, open display shelves facing -X end and -Y front,... |
| `kcab_upper_450_single` | `450x350x760` | `wall` | `kitchen` | `door_main` | 640 | `7b-auto` | Modular 450mm single-door upper wall kitchen cabinet 450x350x760mm, wall back at +Y, front at -Y (mount base at z=1350mm above 900mm... |
| `kcab_upper_600_single` | `600x350x760` | `wall` | `kitchen` | `door_main` | 660 | `7b-auto` | Standard modular 600mm single-door upper wall kitchen cabinet 600x350x760mm, wall back at +Y, front at -Y (designed for wall mount a... |
| `kcab_upper_600_glass_front` | `600x350x760` | `wall` | `kitchen`, `dining` | `door_glass` | 760 | `7b-auto` | Modular 600mm glass-front display upper wall kitchen cabinet 600x350x760mm, wall back at +Y, front at -Y |
| `kcab_upper_900_double` | `900x350x760` | `wall` | `kitchen` | `door_l`, `door_r` | 840 | `7b-auto` | Wide modular 900mm double-door upper wall kitchen cabinet 900x350x760mm, wall back at +Y, front at -Y |
| `kcab_upper_600_bridge_short` | `760x350x420` | `wall` | `kitchen` | `door_l`, `door_r` | 700 | `7b-auto` | Short over-fridge / over-range 760mm bridge upper wall cabinet 760x350x420mm, wall back at +Y, front at -Y |
| `kcab_upper_corner_600` | `600x600x760` | `wall` | `kitchen` | `door_corner` | 820 | `hero-gemini` | Diagonal corner 600x600mm upper wall kitchen cabinet 600x600x760mm, wall backs along +X/+Y, 45-deg front facing -X/-Y |
| `kcab_upper_open_wall_shelves` | `900x260x620` | `wall` | `kitchen`, `dining` | — | 380 | `7b-auto` | Two-tier open floating oak kitchen wall shelves on black steel brackets 900x260x620mm, wall back at +Y, open front at -Y |
| `kitchen_island_butcher_1500` | `1500x860x900` | `floor` | `kitchen` | `drawer_l`, `drawer_r`, `door_l`, `door_r` | 1460 | `hero-gemini` | 1500mm butcher-block kitchen island with doors, drawers, towel bar, and bar-stool overhang 1500x860x900mm, cabinet front at -Y, 260m... |
| `kitchen_island_marble_2100` | `2100x960x900` | `floor` | `kitchen`, `dining` | `drawer_1`, `drawer_2`, `drawer_3`, `door_1`, `door_2`, `door_3` | 1920 | `hero-gemini` | Large 2100mm marble-top breakfast-bar kitchen island 2100x960x900mm, cabinet doors at -Y, 320mm overhang for 3 bar stools along +Y,... |
| `kitchen_island_rolling_cart` | `960x560x880` | `floor` | `kitchen`, `dining` | `drawer_top` | 860 | `7b-auto` | Rolling pine kitchen prep island cart with top drawer and two open slatted racks 960x560x880mm, front at -Y, floor z=0, top deck z=8... |
| `fridge_top_freezer_white` | `760x740x1780` | `floor` | `kitchen`, `basement` | `fridge_door`, `freezer_door` | 1120 | `7b-auto` | Classic 760mm white enamel top-freezer residential refrigerator 760x740x1780mm, front at -Y, floor z=0 |
| `fridge_french_door_steel` | `900x780x1820` | `floor` | `kitchen` | `door_l`, `door_r`, `freezer_drawer` | 1480 | `hero-gemini` | Modern 900mm brushed_steel French-door refrigerator with pull-out bottom freezer drawer 900x780x1820mm, front at -Y, floor z=0 |
| `fridge_retro_mint_rounded` | `720x720x1740` | `floor` | `kitchen`, `basement` | `fridge_door` | 1160 | `hero-gemini` | 1950s retro rounded-corner pastel-mint refrigerator 720x720x1740mm, front at -Y, floor z=0 |
| `fridge_mini_compact` | `500x520x840` | `floor` | `bedroom`, `basement`, `study`, `kitchen` | `fridge_door` | 680 | `7b-auto` | Compact under-counter / dorm mini-fridge 500x520x840mm, front at -Y, floor z=0, flat top z=840mm rated for a microwave |
| `stove_gas_4burner_home` | `760x660x1160` | `floor` | `kitchen` | `oven_door`, `broiler_drawer` | 1480 | `hero-gemini` | 760mm residential 4-burner gas range stove with hinged oven door and bottom broiler drawer 760x660x1160mm, front at -Y, floor z=0, c... |
| `stove_electric_smooth_home` | `760x650x1140` | `floor` | `kitchen` | `oven_door`, `storage_drawer` | 1240 | `7b-auto` | 760mm residential glass-top electric range stove with hinged oven door and storage drawer 760x650x1140mm, front at -Y, floor z=0, co... |
| `stove_pro_6burner_900` | `900x680x960` | `floor` | `kitchen` | `oven_door` | 1520 | `hero-gemini` | 900mm heavy-duty residential 6-burner brushed_steel gas range 900x680x960mm, front at -Y, floor z=0, cooktop z=900mm |
| `oven_wall_double_600` | `600x600x2100` | `floor` | `kitchen` | `oven_door_upper`, `oven_door_lower`, `drawer_bottom`, `door_top` | 1620 | `hero-gemini` | 600mm tall built-in double wall-oven kitchen tower cabinet 600x600x2100mm, front at -Y, floor z=0 |
| `range_hood_home_760_undercab` | `760x500x160` | `wall` | `kitchen` | — | 380 | `7b-auto` | 760mm residential low-profile wall-mount stainless range exhaust hood 760x500x160mm, wall back at +Y, beveled front canopy at -Y |
| `dishwasher_home_600` | `600x600x860` | `floor` | `kitchen` | `dishwasher_door`, `rack_lower` | 1160 | `7b-auto` | 600mm under-counter residential dishwasher (fits cleanly beneath 900mm kitchen counter) 600x600x860mm, front at -Y, floor z=0 |
| `dishwasher_home_450_slim` | `450x600x860` | `floor` | `kitchen` | `dishwasher_door` | 920 | `7b-auto` | 450mm slimline apartment under-counter residential dishwasher 450x600x860mm, front at -Y, floor z=0 |
| `microwave_home_countertop_steel` | `520x400x310` | `countertop` | `kitchen`, `basement` | `microwave_door` | 760 | `7b-auto` | Countertop residential brushed_steel microwave oven with hinged door and turntable 520x400x310mm, front at -Y, base z=0 |
| `microwave_home_retro_red` | `480x380x290` | `countertop` | `kitchen`, `basement` | `microwave_door` | 780 | `7b-auto` | Retro glossy crimson countertop residential microwave with chrome handle and rotary dial 480x380x290mm, front at -Y, base z=0 |
| `microwave_home_over_range` | `760x400x430` | `wall` | `kitchen` | `microwave_door` | 940 | `7b-auto` | 760mm over-the-range wall-mount residential microwave and exhaust combo 760x400x430mm, wall back at +Y, front at -Y |
| `kitchen_sink_double_steel_dropin` | `840x540x420` | `countertop` | `kitchen` | — | 740 | `7b-auto` | Double-bowl brushed_steel drop-in kitchen sink with high-arc gooseneck faucet 840x540x420mm, front at -Y, countertop rim datum at z=... |
| `kitchen_sink_farmhouse_cabinet` | `900x600x1140` | `floor` | `kitchen` | `door_l`, `door_r` | 1280 | `hero-gemini` | 900mm farmhouse apron-front ceramic kitchen sink cabinet complete with gooseneck faucet 900x600x1140mm, front at -Y, floor z=0, coun... |
| `kitchen_sink_single_prep_faucet` | `560x500x400` | `countertop` | `kitchen`, `laundry` | — | 580 | `7b-auto` | Single-bowl brushed_steel prep/bar kitchen sink with pull-down coil-neck faucet 560x500x400mm, front at -Y, rim datum at z=180mm |
| `dining_table_round_oak_4seat` | `1120x1120x750` | `floor` | `dining`, `kitchen` | — | 680 | `7b-auto` | Round 4-seat oak pedestal dining table 1120x1120x750mm, floor z=0, tabletop surface z=750mm |
| `dining_table_rect_farmhouse_6seat` | `1800x920x760` | `floor` | `dining`, `kitchen` | — | 640 | `7b-auto` | Rectangular 6-seat farmhouse pine dining table 1800x920x760mm, floor z=0, tabletop surface z=760mm |
| `dining_table_rect_walnut_8seat` | `2240x1020x760` | `floor` | `dining` | — | 720 | `7b-auto` | Formal 8-seat rectangular mid-century walnut dining table 2240x1020x760mm, floor z=0, tabletop z=760mm |
| `dining_table_drop_leaf_birch` | `1400x820x750` | `floor` | `kitchen`, `dining` | `leaf_l`, `leaf_r` | 880 | `hero-gemini` | Space-saving birch drop-leaf dining table with twin real hinged folding leaves 1400x820x750mm (extended span), floor z=0, tabletop z... |
| `dining_table_bistro_square_2seat` | `800x800x750` | `floor` | `kitchen`, `dining`, `porch` | — | 440 | `7b-auto` | Compact 2-seat square breakfast-nook bistro dining table 800x800x750mm, floor z=0, tabletop z=750mm |
| `dining_chair_windsor_oak` | `460x480x900` | `floor` | `dining`, `kitchen`, `study` | — | 680 | `7b-auto` | Classic spindle-back Windsor oak dining chair 460x480x900mm, front at -Y, floor z=0 |
| `dining_chair_upholstered_walnut` | `480x520x860` | `floor` | `dining`, `study` | — | 580 | `7b-auto` | Mid-century walnut dining chair with upholstered fabric seat and backrest 480x520x860mm, front at -Y, floor z=0 |
| `dining_chair_crossback_pine` | `460x480x890` | `floor` | `dining`, `kitchen`, `porch` | — | 620 | `7b-auto` | Farmhouse X-crossback pine dining chair 460x480x890mm, front at -Y, floor z=0 |
| `dining_bench_farmhouse_1500` | `1500x380x460` | `floor` | `dining`, `kitchen`, `hallway` | — | 440 | `7b-auto` | 1500mm farmhouse pine dining bench sized to slide cleanly under dining_table_rect_farmhouse_6seat 1500x380x460mm, floor z=0 |
| `kitchen_bar_stool_round_oak` | `380x380x650` | `floor` | `kitchen`, `dining`, `basement` | — | 460 | `7b-auto` | Backless round counter-height oak kitchen bar stool 380x380x650mm, floor z=0, sized for 900mm kitchen islands |
| `kitchen_bar_stool_swivel_chrome` | `440x460x920` | `floor` | `kitchen`, `dining`, `basement` | `seat_swivel` | 820 | `7b-auto` | Swivel chrome-and-leather counter kitchen bar stool with backrest 440x460x920mm, front at -Y, floor z=0 |
| `kitchen_bar_stool_industrial_steel` | `420x420x660` | `floor` | `kitchen`, `dining`, `basement` | — | 520 | `7b-auto` | Industrial steel-and-walnut counter stool 420x420x660mm, floor z=0, fits under 900mm kitchen islands |
| `hutch_cabinet_china_farmhouse` | `1320x480x2040` | `floor` | `dining`, `kitchen` | `upper_door_l`, `upper_door_r`, `drawer_l`, `drawer_r`, `lower_door_l`, `lower_door_r` | 1980 | `hero-gemini` | Tall farmhouse dining china hutch cabinet with glass display doors, drawers, and sideboard base 1320x480x2040mm, front at -Y, floor z=0 |
| `sideboard_buffet_walnut` | `1620x460x820` | `floor` | `dining`, `living` | `door_slide_l`, `door_slide_r`, `drawer_1`, `drawer_2`, `drawer_3` | 1580 | `hero-gemini` | Mid-century walnut dining sideboard buffet with sliding doors and three center drawers 1620x460x820mm, front at -Y, floor z=0, servi... |
| `hutch_corner_display_oak` | `840x840x1960` | `floor` | `dining`, `kitchen`, `living` | `upper_door`, `lower_door` | 1340 | `hero-gemini` | Corner oak china display hutch cabinet 840x840x1960mm, perpendicular wall backs at +X/+Y, beveled front facing -X/-Y, floor z=0 |
| `bakers_rack_5tier_steel_oak` | `900x440x1780` | `floor` | `kitchen`, `dining`, `porch` | — | 920 | `7b-auto` | Open 5-tier kitchen baker's rack with microwave counter deck and X-braced steel frame 900x440x1780mm, open front at -Y, floor z=0 |
| `bakers_rack_narrow_pine_utility` | `620x400x1620` | `floor` | `kitchen`, `laundry`, `basement` | — | 720 | `7b-auto` | Compact narrow 4-tier kitchen utility baker's rack 620x400x1620mm, open front at -Y, floor z=0 |

## 5. Window Blinds, Curtains & House Plants (`43` items)

| ID | Dims `[W,D,H]` mm | Mount | Room Roles | Joints | Tris | Tier | Specification Summary |
|---|---|---|---|---|---:|---|---|
| `blind_vertical_1200_sliding` | `1220x110x1520` | `window` | `living`, `bedroom`, `study` | `slats_slide` | 680 | `7b-auto` | 1200mm sideways-sliding vertical louver window blinds 1220x110x1520mm, window wall back at +Y, room face at -Y |
| `blind_vertical_1800_split` | `1820x110x1620` | `window` | `living`, `bedroom`, `dining` | `slats_slide_l`, `slats_slide_r` | 920 | `7b-auto` | 1800mm center-parting sideways-sliding vertical blinds 1820x110x1620mm, window back at +Y, front at -Y |
| `blind_vertical_patio_2400` | `2420x120x2140` | `window` | `living`, `dining`, `bedroom`, `porch` | `slats_slide` | 1120 | `7b-auto` | Full-height 2400mm patio sliding-door vertical blinds 2420x120x2140mm, wall back at +Y, room face at -Y, hem clears floor by 20mm |
| `blind_vertical_c12_3000` | `3000x120x2200` | `window` | `living`, `dining`, `study` | `slats_slide_l`, `slats_slide_r` | 1340 | `hero-gemini` | Exact C12 3000mm picture-window split-draw vertical blinds 3000x120x2200mm, centered on a 3m C12 window bay, wall back at +Y |
| `blind_venetian_oak_900` | `900x70x1240` | `window` | `bedroom`, `kitchen`, `bathroom`, `study` | `blind_raise` | 780 | `7b-auto` | 900mm warm oak horizontal Venetian slat blinds with vertical lift joint 900x70x1240mm, window back at +Y, front at -Y |
| `blind_venetian_aluminium_1200` | `1200x65x1440` | `window` | `living`, `bedroom`, `kitchen`, `study` | `blind_raise` | 860 | `7b-auto` | 1200mm white aluminium horizontal mini-blind Venetian shade with vertical lift joint 1200x65x1440mm, wall back at +Y, front at -Y |
| `blind_venetian_walnut_1500` | `1500x75x1540` | `window` | `living`, `study`, `dining`, `bedroom` | `blind_raise` | 940 | `7b-auto` | 1500mm wide dark walnut horizontal Venetian slat blinds 1500x75x1540mm, window back at +Y, front at -Y |
| `blind_venetian_wide_1800` | `1800x75x1600` | `window` | `living`, `bedroom`, `dining` | `blind_raise` | 1020 | `7b-auto` | 1800mm wide bedroom/living-room white birch-style Venetian horizontal blinds 1800x75x1600mm, window back at +Y, front at -Y |
| `blind_roller_shade_900` | `900x68x1260` | `window` | `kitchen`, `bathroom`, `bedroom` | `shade_raise` | 440 | `7b-auto` | 900mm pull-down fabric roller window shade 900x68x1260mm, window back at +Y, front at -Y |
| `blind_roller_blackout_1200` | `1200x72x1480` | `window` | `bedroom`, `living`, `basement` | `shade_raise` | 460 | `7b-auto` | 1200mm charcoal blackout roller shade blind with cassette housing 1200x72x1480mm, wall back at +Y, front at -Y |
| `blind_roller_wide_1800` | `1800x76x1620` | `window` | `living`, `dining`, `bedroom` | `shade_raise` | 480 | `7b-auto` | 1800mm wide linen-weave living-room roller shade blind 1800x76x1620mm, window back at +Y, front at -Y |
| `blind_roman_pleated_1200` | `1200x75x1440` | `window` | `living`, `bedroom`, `dining`, `kitchen` | `shade_raise` | 660 | `7b-auto` | 1200mm soft-fold pleated fabric Roman shade 1200x75x1440mm, window back at +Y, front at -Y |
| `blind_bamboo_porch_1200` | `1200x85x1600` | `window` | `porch`, `living`, `kitchen` | `shade_raise` | 620 | `7b-auto` | 1200mm woven pine-reed roll-up sun shade for porch or sunroom windows 1200x85x1600mm, wall back at +Y, front at -Y |
| `blind_shutter_louver_1200` | `1220x75x1440` | `window` | `living`, `bedroom`, `dining`, `study` | `shutter_l`, `shutter_r` | 1080 | `7b-auto` | 1200mm interior plantation louvered window shutters with twin real hinged panels 1220x75x1440mm, window back at +Y, room face at -Y |
| `curtain_rod_brass_1400` | `1460x115x76` | `window` | `living`, `bedroom`, `dining` | — | 380 | `7b-auto` | Standalone 1400mm brass curtain rod with faceted ball finials and wall brackets 1460x115x76mm, wall back at +Y, front at -Y |
| `curtain_rod_steel_double_2000` | `2060x155x80` | `window` | `living`, `bedroom`, `dining` | — | 440 | `7b-auto` | Standalone 2000mm matte black steel double curtain rod for sheer + blackout layering 2060x155x80mm, wall back at +Y, front at -Y |
| `curtain_drape_bedroom_1400` | `1460x145x2120` | `window` | `bedroom`, `study` | `curtain_l`, `curtain_r` | 980 | `7b-auto` | 1400mm bedroom pleated draped curtains on brass rod with real sliding panels 1460x145x2120mm, wall back at +Y, room face at -Y |
| `curtain_drape_velvet_1900` | `1960x155x2320` | `window` | `living`, `dining`, `bedroom` | `curtain_l`, `curtain_r` | 1160 | `7b-auto` | Floor-length 1900mm emerald velvet living-room draped curtains on dark steel rod 1960x155x2320mm, wall back at +Y, front at -Y |
| `curtain_drape_sheer_2400` | `2460x145x2260` | `window` | `living`, `dining`, `bedroom`, `porch` | `curtain_l`, `curtain_r` | 1240 | `7b-auto` | 2400mm wide patio-door sheer linen draped curtains on oak pole rod 2460x145x2260mm, wall back at +Y, front at -Y |
| `curtain_cafe_kitchen_1200` | `1220x95x760` | `window` | `kitchen`, `bathroom`, `dining` | `curtain_l`, `curtain_r` | 740 | `7b-auto` | 1200mm half-height kitchen cafe curtains on brass tension rod 1220x95x760mm, window back at +Y, front at -Y |
| `curtain_valance_box_1600` | `1620x150x280` | `window` | `living`, `dining`, `kitchen`, `bedroom` | — | 380 | `7b-auto` | 1600mm tailored fabric-upholstered window cornice valance header 1620x150x280mm, wall back at +Y, open underside to conceal blinds/c... |
| `plant_monstera_terracotta` | `680x680x1080` | `floor` | `living`, `bedroom`, `study`, `dining`, `hallway` | — | 1680 | `hero-gemini` | Lush floor potted Monstera deliciosa house plant in terracotta pot 680x680x1080mm, floor z=0 |
| `plant_snake_tall_ceramic` | `340x340x920` | `floor` | `living`, `bedroom`, `hallway`, `bathroom`, `study` | — | 880 | `7b-auto` | Tall upright Snake Plant (Sansevieria) in ribbed white ceramic cylinder planter 340x340x920mm, floor z=0 |
| `plant_snake_mini_shelf` | `180x180x340` | `shelf` | `living`, `bedroom`, `bathroom`, `kitchen`, `study` | — | 460 | `7b-auto` | Tabletop mini Snake Plant rosette in matte mustard ceramic pot 180x180x340mm, base z=0 for shelf or side table |
| `plant_cactus_column_terracotta` | `380x340x1180` | `floor` | `living`, `study`, `porch`, `bedroom` | — | 960 | `7b-auto` | Tall stylized branching desert cactus in terracotta pot 380x340x1180mm, floor z=0 |
| `plant_cactus_trio_counter` | `340x140x210` | `countertop` | `kitchen`, `living`, `study`, `bedroom` | — | 640 | `7b-auto` | Trio of miniature potted desk cacti on a shallow walnut tray 340x140x210mm, base z=0 for windowsill, shelf, or desk |
| `plant_fern_boston_pedestal` | `640x640x740` | `floor` | `living`, `bathroom`, `porch`, `hallway` | — | 1480 | `hero-gemini` | Lush arching Boston fern in glazed ceramic pot 640x640x740mm, floor z=0 |
| `plant_ficus_tree_woven` | `720x720x1620` | `floor` | `living`, `hallway`, `dining`, `study` | — | 1580 | `hero-gemini` | Tall indoor braided-trunk Ficus tree in woven-ribbed planter basket 720x720x1620mm, floor z=0 |
| `plant_fiddle_leaf_fig` | `660x660x1480` | `floor` | `living`, `bedroom`, `dining`, `hallway` | — | 1420 | `hero-gemini` | Tall Fiddle-Leaf Fig indoor tree in matte white ceramic pot on short oak legs 660x660x1480mm, floor z=0 |
| `plant_bonsai_pine_tray` | `360x260x380` | `shelf` | `living`, `study`, `bedroom`, `dining` | — | 1180 | `hero-gemini` | Sculpted miniature Japanese-style pine Bonsai tree in shallow oval glazed tray 360x260x380mm, base z=0 for shelf, console, or coffee... |
| `plant_pothos_hanging_ceiling` | `380x380x1080` | `ceiling` | `living`, `kitchen`, `bedroom`, `porch`, `bathroom` | — | 1360 | `hero-gemini` | Hanging trailing Pothos vine in suspended ceramic bowl with macrame-style cords 380x380x1080mm, ceiling hook at top z=1080mm, vine t... |
| `plant_pothos_wall_pocket` | `260x170x520` | `wall` | `living`, `kitchen`, `bathroom`, `hallway` | — | 820 | `7b-auto` | Wall-mounted half-cone ceramic planter pocket with cascading trailing pothos vines 260x170x520mm, wall back at +Y, front at -Y |
| `plant_succulent_bowl_terracotta` | `240x240x160` | `countertop` | `living`, `kitchen`, `bathroom`, `study` | — | 760 | `7b-auto` | Potted Echeveria rosette and jade succulent arrangement in shallow terracotta bowl 240x240x160mm, base z=0 for coffee table or count... |
| `plant_aloe_vera_ceramic` | `280x280x360` | `shelf` | `kitchen`, `bathroom`, `living`, `bedroom` | — | 680 | `7b-auto` | Spiky Aloe Vera potted house plant in speckled white ceramic planter 280x280x360mm, base z=0 for windowsill or shelf |
| `plant_palm_parlor_basket` | `760x760x1380` | `floor` | `living`, `dining`, `hallway`, `porch` | — | 1480 | `hero-gemini` | Multi-frond indoor Parlor Palm in textured woven belly basket 760x760x1380mm, floor z=0 |
| `plant_rubber_tree_concrete` | `560x560x1240` | `floor` | `living`, `study`, `hallway` | — | 1120 | `7b-auto` | Indoor Burgundy Rubber Tree (Ficus elastica) in modern cast-concrete planter 560x560x1240mm, floor z=0 |
| `planter_terracotta_saucer_large` | `360x360x340` | `floor` | `living`, `porch`, `hallway`, `kitchen` | — | 380 | `7b-auto` | Standalone empty classic flared terracotta clay planter pot with matching drip saucer 360x360x340mm, floor z=0 |
| `planter_ceramic_fluted_cradle` | `340x340x440` | `floor` | `living`, `bedroom`, `dining`, `hallway` | — | 480 | `7b-auto` | Empty fluted matte-white ceramic planter seated in a mid-century oak X-cradle stand 340x340x440mm, floor z=0 |
| `planter_woven_basket_belly` | `380x380x340` | `floor` | `living`, `bedroom`, `porch` | — | 460 | `7b-auto` | Empty woven-ribbed bulbous belly basket cachepot planter with twin top loop handles 380x380x340mm, floor z=0 |
| `plant_stand_midcentury_walnut` | `340x340x540` | `floor` | `living`, `bedroom`, `hallway`, `dining` | — | 380 | `7b-auto` | Elevated mid-century walnut plant stand pedestal 340x340x540mm, floor z=0, flat circular pot platform at z=540mm (supports pots up t... |
| `plant_stand_corner_3tier_oak` | `620x620x880` | `floor` | `living`, `porch`, `dining`, `hallway` | — | 620 | `7b-auto` | 3-tier staggered corner oak-and-steel plant stand 620x620x880mm, corner back at +X/+Y, floor z=0 |
| `plant_stand_ladder_5tier_pine` | `760x380x1480` | `floor` | `living`, `porch`, `kitchen`, `bedroom` | — | 740 | `7b-auto` | 5-tier A-frame slatted pine plant display ladder shelf 760x380x1480mm, front stepped toward -Y, floor z=0 |
| `planter_window_box_herbs` | `820x220x300` | `window` | `kitchen`, `porch`, `living` | — | 820 | `7b-auto` | Rectangular pine windowsill herb box planter with basil, rosemary, and thyme tufts 820x220x300mm, window back at +Y, base z=0 |
