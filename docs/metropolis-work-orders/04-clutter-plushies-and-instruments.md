# Metropolis Work Order 04 — Clutter, Kitchenware, Tech, Plushies & Musical Instruments

Procedural `sand3d` 1.7.0 work-order catalog (`04-clutter-plushies-and-instruments.jsonl`) for small-to-medium interior props, appliances, cozy plushies, seasonal holiday pieces, and musical instruments built in the chunky, legible Kolmo low-poly aesthetic and tagged for automatic interior furnishing across countertops, shelves, interior cabinet bays, desks, beds, tables, walls, and floors.

## Catalog Summary

- **Total unique items:** `250` (zero overlap with all 411 existing `sand3d/queue.json` IDs)
- **Placement class:** `metric` (100% SI integer millimetres, floor seated at `z = 0`)
- **Pipeline split:** `214` `7b-auto` (local Qwen2.5-Coder 7B <= 4 retries) / `36` `hero-gemini` (complex multi-joint, sculpted organic, or dense multi-prop assemblies)
- **Articulated pieces:** `60` items declaring `67` real `s3d.joint` joints (revolute & prismatic — zero fake doors/lids/drawers)
- **Triangle budget range:** `100` – `2,450` tris (within strict `40..2500` prop envelope)
- **Anti-wafer 8 mm & Connected-Solid compliance:** Every bounding dimension is `>= 14 mm` and every brief enforces `>= 10 mm` minimum solid part thickness plus zero floating/disconnected geometry.

### Counts by Category

| Category | Items | `7b-auto` | `hero-gemini` | Jointed Items |
| :--- | ---: | ---: | ---: | ---: |
| `kitchenware_clutter` | 64 | 60 | 4 | 17 |
| `tech_gaming_office` | 68 | 61 | 7 | 20 |
| `plushies_decor_holiday` | 60 | 46 | 14 | 7 |
| `musical_instruments` | 58 | 47 | 11 | 16 |
| **Total** | **250** | **214** | **36** | **60** |

### Counts by `mount_surface` (Furnishing Algorithm Tags)

| `mount_surface` | Items | Typical Placement Targets |
| :--- | ---: | :--- |
| `countertop` | 36 | Kitchen counters, kitchen islands, bar tops, bathroom vanities |
| `cabinet_interior` | 5 | Pre-arranged open-air shelf clusters sized for `<= 540 x 300 mm` upper/lower cabinet bays |
| `table` | 55 | Dining tables, coffee tables, nightstands, end tables, console tables |
| `desk` | 39 | Office desks, studio workstations, gaming desks, drafting tables |
| `shelf` | 41 | Bookcases, media console shelves, pantry racks, closet shelves, mantels |
| `bed` | 12 | Bed pillows/comforters, sofa corners, window seats |
| `floor` | 52 | Room corners, studio bays, beside desks/sofas, under trees, porch steps |
| `wall` | 10 | Interior wall planes (`+Y` flush against wall back), front doors, fireplace mantels |

## `sand3d` 1.7.0 Engineering & Furnishing Contracts

1. **Valid material presets ONLY:** Every prompt uses strictly `sand3d.materials.PRESETS` (`oak`, `walnut`, `pine`, `birch`, `steel`, `brushed_steel`, `chrome`, `aluminium`, `brass`, `copper`, `painted_metal`, `plastic`, `glossy_plastic`, `rubber`, `glass`, `ceramic`, `fabric`, `velvet`, `leather`, `marble`, `concrete`, `bark`, `leaf`, `moss`, `grass`, `rock`, `soil`, `sand`, `water`, `snow`, `foam`, `light`). Zero invalid presets.
2. **Anti-wafer 8 mm safety margin:** Small clutter pieces (forks, spoons, butter knives, vinyl sleeves, framed art, cymbals, mousepads) are explicitly authored chunky (`>= 10 mm` minimum solid member thickness, `min(dims_mm) >= 14 mm`) so they remain legible in-game and clear the `kolmogorov_mini3d.py` sub-8 mm wafer check cleanly.
3. **Connected-solid floor seating:** Multi-piece sets (`kit_dish_insert_*`, `kit_mug_pair_cluster`, `tech_vr_kit_docked`, `inst_drum_kit_5pc`, `hol_gift_box_cluster_3`, and `hol_pumpkin_trio_cluster`) seat every root item at `z = 0` or connect directly to a shared base/tray/rug within `<= 0.5 mm`.
4. **Pre-arranged `cabinet_interior` inserts:** Five dedicated clusters (`kit_dish_insert_plates_bowls_mugs`, `kit_dish_insert_glassware_row`, `kit_dish_insert_mugs_cluster`, `kit_dish_insert_pantry_cans`, `kit_dish_insert_cookware_nest`) stay inside `<= 520 x 360 x 300 mm` so the auto-furnisher can populate opened kitchen cabinets in one placement call with zero clipping.
5. **Real joints everywhere moving parts belong:** Laptops, clamshell/top-load/tray game consoles, step trash bins, toasters, drip coffee makers, kettles, stand mixer, waffle iron, lidded pots/casseroles, turntables, boomboxes, desk fans, hinged drawers/boxes, upright & baby grand pianos, music stands, trombones, DJ faders, and waving lucky cat all declare explicit `s3d.joint` revolute/prismatic names.

## 1. Countertop & Cabinet Kitchenware (`kitchenware_clutter` — 64 items)

Dining plates, bowls, chunky cutlery, mugs, glasses, cookware, small kitchen appliances, pantry boxes/cans, step trash bins, and pre-arranged `cabinet_interior` shelf dish-set inserts.

| ID | Mount | Room Roles | Dims (mm) | Joints | Tris | Tier | Brief Summary |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `kit_plate_dinner` | `table` | kitchen, dining | 270×270×26 | — | 160 | `7b-auto` | Chunky Kolmo dinner plate (270 mm dia, 26 mm tall, z=0 base) |
| `kit_plate_salad` | `table` | kitchen, dining | 210×210×22 | — | 150 | `7b-auto` | Small Kolmo salad and dessert plate (210 mm dia, 22 mm tall, z=0 base) |
| `kit_plate_stack_4` | `countertop` | kitchen, dining | 270×270×74 | — | 380 | `7b-auto` | Neat countertop stack of 4 identical chunky ceramic (#F5F2EB) 270 mm dinner plates built in a loop wit... |
| `kit_plate_stack_mixed` | `shelf` | kitchen, dining | 270×270×110 | — | 480 | `7b-auto` | Two-tier shelf stack of 4 cream ceramic (#F4EFE4) 270 mm dinner plates (z=0..68 mm) directly topped by... |
| `kit_platter_oval` | `table` | kitchen, dining | 360×240×32 | — | 200 | `7b-auto` | Large oval ceramic (#F7F4EE) serving platter (360 x 240 x 32 mm) |
| `kit_bowl_cereal` | `table` | kitchen, dining | 160×160×76 | — | 200 | `7b-auto` | Chunky breakfast ceramic (#E8C15A mustard exterior, #F7F4EC cream interior) cereal bowl (160 mm dia x... |
| `kit_bowl_ramen` | `table` | kitchen, dining, living | 220×200×104 | — | 320 | `7b-auto` | Deep flared ceramic (#22262D matte indigo outside, #C9382B red inside) ramen bowl (200 mm dia x 92 mm)... |
| `kit_bowl_mixing_steel` | `countertop` | kitchen | 260×260×120 | — | 240 | `7b-auto` | Countertop brushed_steel (#C4C9CE) kitchen mixing bowl (260 mm dia x 120 mm) |
| `kit_bowl_mixing_nested` | `countertop` | kitchen | 260×260×136 | — | 460 | `7b-auto` | Set of 3 nested retro pastel ceramic mixing bowls (large mint #8CC5B0 260 mm outer at z=0, medium butt... |
| `kit_bowl_stack_4` | `shelf` | kitchen, dining | 160×160×168 | — | 440 | `7b-auto` | Vertical shelf stack of 4 chunky ceramic (#F2EFE8) 160 mm cereal bowls |
| `kit_fork_table` | `table` | kitchen, dining | 36×210×14 | — | 120 | `7b-auto` | Chunky Kolmo brushed_steel (#CFD4DA) dinner fork lying flat at z=0 (36 x 210 x 14 mm) |
| `kit_spoon_soup` | `table` | kitchen, dining | 48×200×18 | — | 140 | `7b-auto` | Chunky Kolmo brushed_steel (#CFD4DA) soup spoon lying flat at z=0 (48 x 200 x 18 mm) |
| `kit_knife_butter` | `table` | kitchen, dining | 28×210×16 | — | 110 | `7b-auto` | Chunky Kolmo table butter knife lying flat at z=0 (28 x 210 x 16 mm) |
| `kit_knife_chef` | `countertop` | kitchen | 54×310×24 | — | 180 | `7b-auto` | Heavy low-poly chef knife lying flat on its side at z=0 (54 x 310 x 24 mm) |
| `kit_flatware_place_setting` | `table` | dining, kitchen | 440×310×38 | — | 440 | `7b-auto` | Complete single-seat dining place setting cluster (440 x 310 x 38 mm) |
| `kit_utensil_crock` | `countertop` | kitchen | 150×150×320 | — | 460 | `7b-auto` | Chunky countertop ceramic (#E2DDD2 with #3A6B6C teal base band) cylindrical utensil crock (140 mm dia... |
| `kit_mug_coffee_classic` | `desk` | kitchen, dining, office, living | 126×92×104 | — | 240 | `7b-auto` | Chunky ceramic (#D44D36 glazed tomato red) coffee mug (92 mm outer dia x 104 mm, 12-gon facets) hollow... |
| `kit_mug_diner_cream` | `countertop` | kitchen, dining, office | 128×94×108 | — | 260 | `7b-auto` | Heavy retro diner ceramic (#EFE7D6) coffee mug with flared pedestal foot, thick rolled 12 mm rim, dark... |
| `kit_mug_pair_cluster` | `countertop` | kitchen, dining, living | 230×130×104 | — | 440 | `7b-auto` | Matched pair of chunky ceramic coffee mugs (one cobalt #2D5C8F, one mustard #E2B142) both seated direc... |
| `kit_glass_tumbler` | `table` | kitchen, dining, living | 84×84×136 | — | 180 | `7b-auto` | Heavy-bottomed low-poly drinking tumbler in clear tinted glass (#CFE8EE, 12-gon facets) |
| `kit_glass_tall_highball` | `countertop` | kitchen, dining, living | 78×78×168 | — | 200 | `7b-auto` | Tall faceted highball iced-drink glass (78 mm dia x 168 mm, 12-gon glass #D8EFF2) with thick 20 mm bas... |
| `kit_glass_wine_stem` | `table` | dining, kitchen, living | 88×88×216 | — | 280 | `7b-auto` | Chunky Kolmo stemmed wine glass (88 mm dia x 216 mm, 12-gon glass #DDEFF2) |
| `kit_pitcher_water` | `table` | kitchen, dining | 190×140×240 | — | 340 | `7b-auto` | Countertop faceted 12-gon glass (#CBE7ED) water pitcher (140 mm body dia x 240 mm tall) with thick sol... |
| `kit_frying_pan_skillet` | `countertop` | kitchen | 280×460×64 | — | 280 | `7b-auto` | Heavy dark steel (#2C2F34) cast skillet frying pan (280 mm pan dia, 460 mm total depth w/ handle, 64 m... |
| `kit_frying_pan_copper` | `countertop` | kitchen | 260×440×60 | — | 280 | `7b-auto` | Gleaming copper (#C77346) sauté frying pan with brushed_steel (#D0D5DA) interior basin (260 mm dia x 5... |
| `kit_saucepan_lidded` | `countertop` | kitchen | 200×360×168 | `lid_lift` | 380 | `7b-auto` | Brushed_steel (#C8CDD3) 2-quart saucepan (200 mm dia x 116 mm hollowed pot, 16-gon, >=10 mm walls) wit... |
| `kit_stockpot_lidded` | `countertop` | kitchen | 290×240×250 | `lid_lift` | 420 | `7b-auto` | Tall brushed_steel (#C3C8CE) soup stockpot (240 mm dia x 195 mm tall, hollowed >=12 mm wall, 16-gon) w... |
| `kit_dutch_oven_enamel` | `countertop` | kitchen, dining | 300×240×185 | `lid_lift` | 440 | `7b-auto` | Chunky heirloom enameled painted_metal (#C9342B cherry red outside, #F4EFE3 cream inside) Dutch oven p... |
| `kit_baking_sheet_tray` | `countertop` | kitchen | 420×300×24 | — | 140 | `7b-auto` | Rimmed aluminium (#CFD4DA) rectangular baking sheet pan (420 x 300 x 24 mm) |
| `kit_tea_kettle_whistle` | `countertop` | kitchen | 220×200×230 | `whistle_cap_hinge` | 440 | `7b-auto` | Retro domed stovetop whistling tea kettle (200 mm base dia x 230 mm high) |
| `kit_kettle_electric` | `countertop` | kitchen, office | 220×160×250 | `lid_hinge` | 420 | `7b-auto` | Cordless countertop electric kettle (220 x 160 x 250 mm) |
| `kit_toaster_2slice` | `countertop` | kitchen | 280×180×200 | `lever_slide` | 380 | `7b-auto` | Classic 1950s chrome (#D7DCE2) 2-slice countertop toaster on four rubber (#242629) feet (280 x 180 x 2... |
| `kit_toaster_4slice` | `countertop` | kitchen | 320×290×205 | `lever_left_slide`, `lever_right_slide` | 480 | `7b-auto` | Wide pastel painted_metal (#88C5BC retro mint) 4-slice family toaster with chrome (#DCE0E6) top plate... |
| `kit_coffee_maker_drip` | `countertop` | kitchen, office | 220×270×340 | `brew_lid_hinge` | 560 | `7b-auto` | Countertop 12-cup drip coffee maker (220 x 270 x 340 mm) |
| `kit_french_press` | `countertop` | kitchen, dining | 150×110×230 | `plunger_slide` | 380 | `7b-auto` | Countertop glass (#D5EBF0) French press coffee maker (110 mm dia x 230 mm) wrapped in a chunky chrome... |
| `kit_blender_countertop` | `countertop` | kitchen | 200×200×410 | `lid_lift` | 480 | `7b-auto` | Chunky retro countertop blender (200 x 200 x 410 mm) |
| `kit_stand_mixer` | `countertop` | kitchen | 230×350×360 | `head_tilt_hinge` | 780 | `hero-gemini` | Iconic heavy painted_metal (#E86A58 coral red) countertop stand mixer (230 x 350 x 360 mm) |
| `kit_waffle_iron` | `countertop` | kitchen | 250×280×120 | `top_lid_hinge` | 380 | `7b-auto` | Clamshell chrome (#D6DBE1) round countertop waffle maker (250 x 280 x 120 mm) |
| `kit_microwave_dish_covered` | `countertop` | kitchen, dining | 240×210×115 | `lid_lift` | 300 | `7b-auto` | Round microwave-safe ceramic (#E6EFEA pale sage) casserole dish (210 mm dia x 74 mm hollowed bowl, >=1... |
| `kit_cutting_board_oak` | `countertop` | kitchen | 380×260×28 | — | 140 | `7b-auto` | Thick butcher-block oak (#B3834E) countertop cutting board (380 x 260 x 28 mm) built from alternating... |
| `kit_cutting_board_bread` | `countertop` | kitchen, dining | 440×200×120 | — | 280 | `7b-auto` | Long walnut (#664125) paddle bread cutting board (440 x 200 x 24 mm) with rounded grip handle and hang... |
| `kit_knife_block_set` | `countertop` | kitchen | 120×230×250 | — | 380 | `7b-auto` | Angled countertop oak (#A97945) knife block (120 x 210 x 200 mm sloped rectangular wedge block at z=0)... |
| `kit_spice_jar_single` | `shelf` | kitchen | 56×56×112 | — | 140 | `7b-auto` | Small 8-gon glass (#DCEEF0) countertop spice jar (56 mm dia x 112 mm) filled inside with paprika-red s... |
| `kit_spice_rack_tiered` | `countertop` | kitchen | 300×140×220 | — | 620 | `7b-auto` | Two-tier open birch (#D4AE7C) countertop spice rack (300 x 140 x 220 mm) with side cheeks, retaining r... |
| `kit_salt_pepper_shakers` | `table` | kitchen, dining | 132×74×108 | — | 320 | `7b-auto` | Paired square retro diner glass (#D8EDF0) salt and pepper shakers (each 48 x 48 x 94 mm, filled with s... |
| `kit_oil_vinegar_cruets` | `countertop` | kitchen, dining | 156×86×260 | — | 380 | `7b-auto` | Pair of tall tapered square glass (#D3EAE6) olive-oil and balsamic-vinegar cruet bottles (holding gold... |
| `kit_cereal_box` | `countertop` | kitchen, dining | 200×72×300 | — | 100 | `7b-auto` | Chunky breakfast cereal retail box (200 x 72 x 300 mm) seated upright at z=0 in bright marigold matte... |
| `kit_milk_carton` | `countertop` | kitchen, dining | 96×96×240 | — | 130 | `7b-auto` | Classic gable-top half-gallon milk carton (96 x 96 x 240 mm) in crisp off-white plastic (#F4F5F7) with... |
| `kit_soup_can_single` | `shelf` | kitchen | 76×76×112 | — | 130 | `7b-auto` | Chunky pantry tin soup can (76 mm dia x 112 mm, 12-gon facets) |
| `kit_soup_can_stack_3` | `shelf` | kitchen | 164×80×224 | — | 340 | `7b-auto` | Pantry pyramid cluster of 3 chunky 76 x 112 mm tin soup cans (12-gon) |
| `kit_pasta_jar_tall` | `countertop` | kitchen | 110×110×280 | `lid_hinge` | 340 | `7b-auto` | Tall cylindrical glass (#D6ECEF) dry-pasta pantry canister (110 mm dia x 280 mm, 12-gon) housing a chu... |
| `kit_peanut_butter_jar` | `shelf` | kitchen | 96×96×144 | — | 170 | `7b-auto` | Stubby cylindrical pantry peanut butter jar (96 mm dia x 144 mm, 12-gon) |
| `kit_fruit_bowl_full` | `table` | kitchen, dining | 280×280×175 | — | 740 | `hero-gemini` | Wide flared walnut (#734B2B) or glazed ceramic (#E7DFD2) fruit bowl (280 mm dia x 96 mm, 16-gon hollow... |
| `kit_dish_drying_rack` | `countertop` | kitchen | 440×320×195 | — | 820 | `hero-gemini` | Countertop sink-side dish drying rack (440 x 320 x 195 mm) |
| `kit_paper_towel_holder` | `countertop` | kitchen | 150×150×330 | — | 220 | `7b-auto` | Weighted countertop paper towel stand (150 mm dia x 330 mm) |
| `kit_trash_bin_step` | `floor` | kitchen, office, bathroom | 320×360×640 | `step_pedal_hinge`, `lid_hinge` | 520 | `7b-auto` | Tall cylindrical brushed_steel (#C4C9CF) kitchen step trash bin (320 mm body dia x 640 mm tall, 16-gon) |
| `kit_trash_bin_rect_step` | `floor` | kitchen, office | 420×320×660 | `step_pedal_hinge`, `lid_hinge` | 500 | `7b-auto` | Modern rectangular matte painted_metal (#343A40 charcoal) kitchen step trash & recycling bin (420 x 32... |
| `kit_bread_box_rolltop` | `countertop` | kitchen | 380×260×190 | `lid_hinge` | 420 | `7b-auto` | Retro countertop oak (#AD7F4A) roll-top bread box (380 x 260 x 190 mm) |
| `kit_colander_pasta` | `countertop` | kitchen | 280×230×132 | — | 340 | `7b-auto` | Vintage enameled painted_metal (#428B8A teal) pasta colander (230 mm bowl dia x 132 mm, 16-gon) |
| `kit_dish_insert_plates_bowls_mugs` | `cabinet_interior` | kitchen, dining | 500×280×165 | — | 950 | `hero-gemini` | Open-air pre-arranged interior shelf dish-set insert cluster (500 x 280 x 165 mm, no enclosure) sized... |
| `kit_dish_insert_glassware_row` | `cabinet_interior` | kitchen, dining | 420×240×216 | — | 780 | `7b-auto` | Open-air pre-arranged interior shelf glassware insert cluster (420 x 240 x 216 mm, no enclosure) sized... |
| `kit_dish_insert_mugs_cluster` | `cabinet_interior` | kitchen, dining, office | 400×240×104 | — | 840 | `7b-auto` | Open-air pre-arranged interior shelf mug cluster (400 x 240 x 104 mm, no enclosure) |
| `kit_dish_insert_pantry_cans` | `cabinet_interior` | kitchen, closet | 520×260×300 | — | 720 | `7b-auto` | Open-air pre-arranged pantry shelf dry-goods cluster (520 x 260 x 300 mm, no enclosure) |
| `kit_dish_insert_cookware_nest` | `cabinet_interior` | kitchen | 480×360×180 | — | 680 | `7b-auto` | Open-air pre-arranged lower-shelf cookware nest (480 x 360 x 180 mm, no enclosure) |

## 2. Living, Gaming, VR & Office Clutter (`tech_gaming_office` — 68 items)

Remotes, Kolmo-era slab/cartridge/handheld game consoles, controllers, VR headsets & docked kits, desktop PCs, CRT/flat/ultrawide monitors, keyboards, hinged laptops, routers, alarm clocks, office stationery, standalone & shelf-filler book rows, open/boxed board games, vinyl crates, turntables, boomboxes, VHS stacks, fans, and power strips.

| ID | Mount | Room Roles | Dims (mm) | Joints | Tris | Tier | Brief Summary |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `tech_tv_remote` | `table` | living, bedroom | 54×210×24 | — | 220 | `7b-auto` | Chunky low-poly black plastic (#23262A) TV remote control lying flat at z=0 (54 x 210 x 24 mm) |
| `tech_tv_remote_universal` | `table` | living, bedroom | 60×224×28 | — | 240 | `7b-auto` | Retro brushed_steel-silver (#C4C9CF) curved universal media remote (60 x 224 x 28 mm) with tapered rub... |
| `game_console_monolith_disc` | `shelf` | living, bedroom | 300×184×78 | `disc_tray_slide` | 440 | `7b-auto` | Iconic 2000s Kolmo-era matte-black plastic (#1D2025) stepped horizontal slab disc game console (300 x... |
| `game_console_monolith_vertical` | `shelf` | living, bedroom | 110×196×316 | `disc_tray_slide` | 460 | `7b-auto` | Vertical standing edition of the ribbed matte-black plastic (#1D2025) 2000s monolith disc game console... |
| `game_console_topload_disc` | `shelf` | living, bedroom | 270×196×68 | `disc_lid_hinge` | 420 | `7b-auto` | Chunky mid-90s warm-grey plastic (#C8C9C3) top-loading disc game console (270 x 196 x 68 mm) |
| `game_console_cartridge_retro` | `shelf` | living, bedroom | 244×204×112 | — | 380 | `7b-auto` | Classic 16-bit boxy grey plastic (#CFD1CC) retro cartridge console (244 x 204 x 112 mm) with royal-pur... |
| `game_console_handheld_brick` | `desk` | bedroom, living, office | 92×36×150 | — | 280 | `7b-auto` | Chunky retro upright pocket handheld game console standing on its flat bottom edge (92 x 36 x 150 mm)... |
| `game_console_handheld_clamshell` | `desk` | bedroom, living, office | 148×86×44 | `screen_hinge` | 360 | `7b-auto` | Foldable dual-screen clamshell portable game console (148 x 86 x 44 mm closed) in metallic cobalt glos... |
| `game_controller_dual_analog` | `table` | living, bedroom | 158×102×56 | — | 380 | `7b-auto` | Classic Kolmo horned dual-analog gamepad controller (158 x 102 x 56 mm) in charcoal plastic (#262A30) |
| `game_controller_retro_pad` | `table` | living, bedroom | 146×64×28 | — | 240 | `7b-auto` | Chunky retro dogbone 6-button game controller (146 x 64 x 28 mm) in light grey plastic (#C6C9C4) with... |
| `game_controller_arcade_stick` | `table` | living, bedroom, studio | 340×220×126 | — | 440 | `7b-auto` | Heavy tabletop fighting-game arcade joystick controller box (340 x 220 x 126 mm) |
| `game_cases_stack_vertical` | `shelf` | living, bedroom | 108×140×192 | — | 200 | `7b-auto` | Tidy upright shelf row of 6 chunky keep-case disc game boxes (each 16 x 140 x 192 mm, total 108 mm wid... |
| `game_cases_stack_horizontal` | `table` | living, bedroom | 196×152×86 | — | 180 | `7b-auto` | Casual tabletop flat stack of 5 chunky disc game cases (each 190 x 136 x 16 mm) stacked from z=0 to z=... |
| `game_cartridge_stack` | `shelf` | living, bedroom | 134×118×84 | — | 200 | `7b-auto` | Stack of 4 chunky retro game cartridges (each 132 x 114 x 20 mm with stepped lower edge connector notc... |
| `tech_vr_headset` | `desk` | living, bedroom, office, studio | 210×240×114 | — | 460 | `7b-auto` | Chunky standalone VR headset resting at z=0 (210 x 240 x 114 mm) |
| `tech_vr_controllers_pair` | `desk` | living, bedroom, office, studio | 220×126×136 | — | 460 | `7b-auto` | Matched left and right VR motion controllers both seated upright on their flat grip bases at z=0 (220... |
| `tech_vr_kit_docked` | `desk` | living, office, studio | 280×260×168 | — | 760 | `hero-gemini` | Complete docked VR headset and twin motion controllers kit seated on a unified walnut (#6B4527) and br... |
| `tech_pc_tower_beige` | `floor` | office, bedroom, studio | 210×460×440 | `optical_tray_slide` | 440 | `7b-auto` | Classic late-90s beige painted_metal (#DDD7C5) ATX mid-tower desktop PC case on 4 rubber feet (210 x 4... |
| `tech_pc_tower_glass` | `floor` | office, bedroom, studio | 220×450×460 | `side_panel_hinge` | 660 | `7b-auto` | Modern matte-black steel (#23262B) gaming PC tower (220 x 450 x 460 mm) with hollowed main chamber hou... |
| `tech_monitor_crt_17` | `desk` | office, bedroom, studio | 420×430×420 | `swivel_base` | 520 | `7b-auto` | Chunky late-90s beige plastic (#DBD4C2) 17-inch CRT computer monitor (420 x 430 x 420 mm) |
| `tech_monitor_flat_24` | `desk` | office, bedroom, studio | 560×190×410 | `tilt_hinge` | 320 | `7b-auto` | Clean 24-inch flat LCD desktop monitor (560 x 190 x 410 mm) |
| `tech_monitor_ultrawide` | `desk` | office, studio | 810×220×450 | `tilt_hinge` | 420 | `7b-auto` | 34-inch faceted curved ultrawide studio monitor (810 x 220 x 450 mm) |
| `tech_keyboard_mechanical` | `desk` | office, bedroom, studio | 330×126×38 | — | 360 | `7b-auto` | Chunky Kolmo 65% mechanical desktop keyboard (330 x 126 x 38 mm) |
| `tech_keyboard_fullsize` | `desk` | office, bedroom | 456×168×42 | — | 440 | `7b-auto` | Vintage heavy beige plastic (#DDD6C3) full-size 104-key mechanical keyboard (456 x 168 x 42 mm) |
| `tech_mouse_and_pad` | `desk` | office, bedroom, studio | 260×220×52 | — | 240 | `7b-auto` | Desktop mouse and mousepad pair (260 x 220 x 52 mm) |
| `tech_laptop_clamshell` | `desk` | office, bedroom, living, studio | 356×244×32 | `lid_hinge` | 380 | `7b-auto` | Modern 15-inch brushed aluminium (#CDD2D8) clamshell laptop (356 x 244 x 32 mm closed) |
| `tech_laptop_retro_thick` | `desk` | office, bedroom, studio | 340×270×48 | `lid_hinge` | 420 | `7b-auto` | Chunky early-2000s matte-black rubberized plastic (#22252A) workstation laptop (340 x 270 x 48 mm closed) |
| `tech_wifi_router` | `shelf` | office, living, hallway | 240×160×170 | — | 280 | `7b-auto` | Chunky dual-band Wi-Fi router (240 x 160 x 170 mm) |
| `tech_desktop_speakers_pair` | `desk` | office, bedroom | 280×124×194 | — | 380 | `7b-auto` | Pair of retro late-90s beige plastic (#DCD5C4) 2.0 computer speakers seated side by side at z=0 (each... |
| `tech_desk_lamp_architect` | `desk` | office, bedroom, studio | 200×360×480 | `arm_hinge`, `shade_hinge` | 520 | `7b-auto` | Classic counterbalanced painted_metal (#2E5A4C dark emerald) architect desk lamp (200 x 360 x 480 mm) |
| `tech_webcam_clip` | `desk` | office, studio, bedroom | 96×68×76 | — | 200 | `7b-auto` | Chunky pill-shaped desktop streaming webcam seated on its folded weighted rubber (#26292E) clip foot a... |
| `tech_headphones_stand` | `desk` | office, studio, bedroom | 190×150×280 | — | 480 | `7b-auto` | Over-ear studio headphones resting cleanly on a walnut (#6A4426) T-bar desk stand (190 x 150 x 280 mm) |
| `tech_alarm_clock_twinbell` | `table` | bedroom, office | 124×68×168 | `hammer_pivot` | 440 | `7b-auto` | Classic twin-bell analog bedside alarm clock (124 x 68 x 168 mm) |
| `tech_alarm_clock_digital` | `table` | bedroom, office | 168×104×76 | — | 240 | `7b-auto` | Retro 1980s bedside LED digital clock radio (168 x 104 x 76 mm) |
| `desk_stapler_hinged` | `desk` | office, bedroom | 44×168×64 | `arm_hinge` | 240 | `7b-auto` | Iconic crimson painted_metal (#C92D26) heavy desktop stapler (44 x 168 x 64 mm) |
| `desk_tape_dispenser` | `desk` | office, bedroom | 68×164×84 | — | 260 | `7b-auto` | Weighted desktop scotch-tape dispenser (68 x 164 x 84 mm) |
| `desk_tape_roll_masking` | `desk` | office, studio, closet | 108×108×48 | — | 160 | `7b-auto` | Loose chunky roll of painter/masking tape lying flat at z=0 (108 mm outer dia x 48 mm tall, 16-gon) |
| `desk_tape_roll_duct` | `shelf` | office, studio, closet | 124×124×52 | — | 160 | `7b-auto` | Heavy loose roll of silver duct tape lying flat at z=0 (124 mm outer dia x 52 mm tall, 16-gon) |
| `desk_scissors_office` | `desk` | office, kitchen, bedroom | 84×214×18 | `blade_pivot` | 280 | `7b-auto` | Chunky Kolmo office scissors lying flat at z=0 (84 x 214 x 18 mm) |
| `desk_pen_cup_filled` | `desk` | office, bedroom, studio | 104×104×196 | — | 380 | `7b-auto` | Hexagonal glazed ceramic (#3B6B8C slate blue) desk pen cup (92 mm dia x 114 mm, hollowed >=10 mm wall)... |
| `desk_organizer_caddy` | `desk` | office, bedroom | 260×160×144 | `drawer_slide` | 440 | `7b-auto` | Tiered birch (#D5B17E) desktop stationery organizer (260 x 160 x 144 mm) |
| `desk_letter_tray_double` | `desk` | office | 260×340×168 | — | 320 | `7b-auto` | Two-tier stacked matte-black painted_metal (#2D3138) desktop inbox/outbox letter tray (260 x 340 x 168... |
| `desk_binder_ring_upright` | `shelf` | office, bedroom | 64×268×314 | — | 160 | `7b-auto` | Thick 3-ring office binder standing upright at z=0 (64 x 268 x 314 mm) |
| `desk_binder_row_4` | `shelf` | office | 260×268×314 | — | 420 | `7b-auto` | Shelf-filling row of 4 thick office ring binders standing snugly side by side at z=0 (260 x 268 x 314... |
| `desk_notebook_spiral` | `desk` | office, bedroom, living | 196×252×24 | — | 240 | `7b-auto` | Chunky closed spiral-bound college notebook lying flat at z=0 (196 x 252 x 24 mm) |
| `desk_notebook_open_pen` | `desk` | office, bedroom, studio | 360×240×36 | — | 260 | `7b-auto` | Open lay-flat hardcover journal (360 x 240 x 36 mm) with burgundy leather (#6E262E) flat cover base at... |
| `desk_calculator_retro` | `desk` | office | 136×188×38 | — | 240 | `7b-auto` | Chunky angled retro beige plastic (#DCD5C4) desktop calculator (136 x 188 x 38 mm) |
| `desk_globe_mini` | `desk` | office, living, bedroom | 210×210×310 | `globe_spin` | 440 | `7b-auto` | Classic desktop terrestrial globe (210 x 210 x 310 mm) |
| `desk_book_hardcover_single` | `table` | living, bedroom, office | 168×240×38 | — | 140 | `7b-auto` | Chunky single clothbound hardcover book lying flat at z=0 (168 x 240 x 38 mm) |
| `desk_book_paperback_single` | `table` | living, bedroom, office | 138×208×30 | — | 110 | `7b-auto` | Chunky trade paperback novel lying flat at z=0 (138 x 208 x 30 mm) |
| `desk_book_stack_horiz_4` | `table` | living, bedroom, office | 260×210×148 | — | 360 | `7b-auto` | Horizontal coffee-table stack of 4 graduated hardcover books (bottom 250 x 195 x 42 mm navy fabric #25... |
| `desk_book_stack_vert_6` | `shelf` | living, bedroom, office | 240×176×260 | — | 440 | `7b-auto` | Shelf-filling vertical standing block of 6 varied-height, varied-thickness hardcover books packed shou... |
| `desk_book_row_angled_shelf` | `shelf` | living, bedroom, office | 380×180×264 | — | 600 | `7b-auto` | Lived-in bookcase shelf-filler book row (380 x 180 x 264 mm) |
| `desk_bookends_pair_loaded` | `shelf` | living, office, bedroom | 320×176×256 | — | 460 | `7b-auto` | Pair of heavy cream marble (#E8E3D9) stepped geometric L-bookends flanking and clamping 5 upright vari... |
| `game_board_boxes_stack_3` | `shelf` | living, closet, bedroom | 410×280×186 | — | 240 | `7b-auto` | Closet or game-shelf stack of 3 chunky rectangular family board game boxes seated flat at z=0..186 mm |
| `game_board_chess_open` | `table` | living, office, bedroom | 420×420×92 | — | 1150 | `hero-gemini` | Open mid-game chunky chess board (420 x 420 x 92 mm) |
| `game_board_checkers_open` | `table` | living, dining, bedroom | 380×380×48 | — | 520 | `7b-auto` | Open retro red-and-black checkers game board (380 x 380 x 48 mm) |
| `game_board_mogul_open` | `table` | living, dining | 480×480×56 | — | 880 | `hero-gemini` | Open parody property-trading board game 'Rent Baron' (480 x 480 x 56 mm) |
| `tech_vinyl_record_sleeve` | `shelf` | living, bedroom, studio | 356×20×316 | — | 160 | `7b-auto` | Chunky upright 12-inch vinyl LP record in sleeve (356 x 20 x 316 mm) |
| `tech_vinyl_crate_filled` | `floor` | living, bedroom, studio | 360×360×340 | — | 560 | `7b-auto` | Slatted pine (#CE9F66) record milk crate (360 x 360 x 310 mm with side cutout grip rails and corner po... |
| `tech_turntable_hifi` | `table` | living, studio, bedroom | 440×360×148 | `dust_cover_hinge` | 760 | `hero-gemini` | Classic hi-fi belt-drive vinyl record turntable (440 x 360 x 148 mm) |
| `tech_boombox_retro` | `table` | living, bedroom, studio, porch | 520×160×290 | `cassette_door_hinge` | 740 | `hero-gemini` | Chunky 1980s portable stereo ghettoblaster boombox (520 x 160 x 290 mm) |
| `tech_vhs_tape_stack_5` | `table` | living, bedroom | 200×120×145 | — | 240 | `7b-auto` | Flat living-room stack of 5 retro VHS video cassettes in slipcases (each 192 x 108 x 28 mm, total 145... |
| `tech_vhs_row_shelf` | `shelf` | living, bedroom, closet | 240×120×196 | — | 300 | `7b-auto` | Upright media-shelf row of 8 chunky retro VHS video cassette boxes standing flush at z=0 (240 x 120 x... |
| `tech_desk_fan_oscillating` | `desk` | office, bedroom, living | 280×210×370 | `head_oscillate`, `blade_spin` | 780 | `hero-gemini` | Vintage retro tabletop oscillating desk fan (280 x 210 x 370 mm) |
| `tech_power_strip_6outlet` | `floor` | office, living, studio, bedroom | 310×68×36 | — | 240 | `7b-auto` | Heavy-duty 6-outlet surge-protector power strip lying flat at z=0 (310 x 68 x 36 mm) |
| `tech_rotary_phone` | `table` | living, hallway, office, bedroom | 224×210×134 | — | 660 | `hero-gemini` | Classic chunky avocado-green glossy_plastic (#6F8F46) desktop rotary telephone (224 x 210 x 134 mm) |
| `tech_camera_slr_vintage` | `shelf` | office, bedroom, studio, living | 146×112×96 | — | 380 | `7b-auto` | Vintage 35mm SLR film camera resting upright at z=0 (146 x 112 x 96 mm) |

## 3. Plushies, Toys, Decor & Holiday (`plushies_decor_holiday` — 60 items)

Classic & patchwork teddy bears, 10 chunky faceted marshmallow squishies (cat, frog, axolotl, mushroom, boba cup, bear, ghost, capybara, bee, shark), rubber ducks, lava lamp, snow globes, trophies, framed gallery art & posters, wall clocks, full/bare/tabletop Christmas trees, wrapped gift boxes, wreath, pumpkins/jack-o-lantern, candles, incense burners, and ceramic figurines.

| ID | Mount | Room Roles | Dims (mm) | Joints | Tris | Tier | Brief Summary |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `plush_bear_classic_teddy` | `bed` | bedroom, living | 240×210×310 | — | 820 | `hero-gemini` | Seated chunky Kolmo classic teddy bear plushie (240 x 210 x 310 mm, z=0 seated) |
| `plush_bear_patchwork` | `bed` | bedroom, living | 240×210×310 | — | 860 | `hero-gemini` | Seated quirky patchwork teddy bear plushie (240 x 210 x 310 mm, 12-gon facets) |
| `plush_bear_polar_sleepy` | `bed` | bedroom, living | 210×360×160 | — | 620 | `7b-auto` | Sprawled belly-down sleepy polar bear plushie resting flat at z=0 (210 x 360 x 160 mm, 12-gon facets) |
| `plush_bunny_floppy` | `bed` | bedroom, living | 210×190×320 | — | 660 | `7b-auto` | Seated blush-pink velvet (#E8B4BC) floppy-eared bunny plushie (210 x 190 x 320 mm, 12-gon facets) |
| `plush_dino_chonky` | `shelf` | bedroom, living | 220×310×280 | — | 760 | `hero-gemini` | Adorable chonky standing plush dinosaur (220 x 310 x 280 mm, 12-gon facets) |
| `plush_octopus_plump` | `bed` | bedroom, living | 280×280×210 | — | 820 | `hero-gemini` | Plump coral-pink velvet (#E67572) octopus plushie seated flat at z=0 (280 x 280 x 210 mm, 12-gon facets) |
| `plush_squish_cat` | `bed` | bedroom, living, office | 240×220×260 | — | 520 | `7b-auto` | Chunky faceted marshmallow-egg oval calico cat squishy plushie (240 x 220 x 260 mm, 12-gon dome/sphere... |
| `plush_squish_frog` | `bed` | bedroom, living, office | 240×220×250 | — | 480 | `7b-auto` | Chunky faceted marshmallow oval mint-green frog squishy plushie (240 x 220 x 250 mm, 12-gon) |
| `plush_squish_axolotl` | `bed` | bedroom, living, studio | 290×230×250 | — | 660 | `hero-gemini` | Chunky faceted marshmallow oval bubblegum-pink axolotl squishy plushie (290 x 230 x 250 mm, 12-gon) |
| `plush_squish_mushroom` | `shelf` | bedroom, living, office | 240×240×270 | — | 520 | `7b-auto` | Chunky faceted marshmallow oval toadstool mushroom squishy plushie (240 x 240 x 270 mm, 12-gon) |
| `plush_squish_boba_cup` | `desk` | bedroom, living, office | 210×210×310 | — | 540 | `7b-auto` | Chunky faceted marshmallow milk-tea boba cup squishy plushie (210 x 210 x 310 mm, 12-gon) |
| `plush_squish_bear` | `bed` | bedroom, living | 240×220×260 | — | 480 | `7b-auto` | Chunky faceted marshmallow oval honey-brown bear squishy plushie (240 x 220 x 260 mm, 12-gon) |
| `plush_squish_ghost` | `shelf` | bedroom, living, office | 230×230×270 | — | 500 | `7b-auto` | Chunky faceted marshmallow spooky-cute ghost squishy plushie (230 x 230 x 270 mm, 12-gon) |
| `plush_squish_capybara` | `desk` | bedroom, living, office | 240×240×290 | — | 620 | `hero-gemini` | Chunky faceted marshmallow oval chill capybara squishy plushie (240 x 240 x 290 mm, 12-gon) |
| `plush_squish_bee` | `bed` | bedroom, living | 250×220×240 | — | 500 | `7b-auto` | Chunky faceted marshmallow oval bumblebee squishy plushie (250 x 220 x 240 mm, 12-gon) |
| `plush_squish_shark` | `bed` | bedroom, living | 260×230×260 | — | 520 | `7b-auto` | Chunky faceted marshmallow oval friendly shark squishy plushie (260 x 230 x 260 mm, 12-gon) |
| `decor_rubber_duck_classic` | `shelf` | bathroom, bedroom, office | 110×134×122 | — | 380 | `7b-auto` | Iconic bright canary-yellow glossy_plastic (#F7CF2E) classic bath rubber duck (110 x 134 x 122 mm, 12-... |
| `decor_rubber_duck_giant` | `table` | living, bedroom, studio, bathroom | 200×240×224 | — | 520 | `7b-auto` | Oversized shelf-statement bright-yellow glossy_plastic (#F7CF2E) rubber duck (200 x 240 x 224 mm, 12-g... |
| `decor_lava_lamp` | `desk` | bedroom, living, studio, office | 120×120×420 | — | 580 | `hero-gemini` | Retro 1970s groovy lava lamp (120 mm dia x 420 mm, 16-gon) |
| `decor_snow_globe_cabin` | `shelf` | living, bedroom, office | 130×130×174 | — | 660 | `hero-gemini` | Charming collectible snow globe (130 mm dia x 174 mm, 16-gon) |
| `decor_snow_globe_city` | `shelf` | living, office, bedroom | 136×136×178 | — | 680 | `hero-gemini` | Souvenir metropolis skyline snow globe (136 mm dia x 178 mm, 16-gon) |
| `decor_trophy_cup_gold` | `shelf` | office, bedroom, living, studio | 190×130×340 | — | 520 | `7b-auto` | Championship gold loving-cup trophy (190 x 130 x 340 mm, 12-gon) |
| `decor_trophy_star_award` | `shelf` | office, studio, living | 120×120×260 | — | 320 | `7b-auto` | Modern faceted gold star award trophy (120 x 120 x 260 mm) |
| `decor_frame_art_landscape` | `wall` | living, bedroom, dining, office, hallway | 720×36×520 | — | 240 | `7b-auto` | Chunky gallery-framed horizontal landscape art piece (720 x 36 x 520 mm) |
| `decor_frame_art_portrait` | `wall` | living, bedroom, hallway, office | 460×36×640 | — | 240 | `7b-auto` | Vertical stepped brass (#CE9E44) gallery art frame (460 x 36 x 640 mm) enclosing a recessed cream plas... |
| `decor_frame_poster_retro` | `wall` | bedroom, studio, living, office | 620×28×920 | — | 220 | `7b-auto` | Large framed retro music/racing concert wall poster (620 x 28 x 920 mm) |
| `decor_frame_shadowbox_grid` | `wall` | living, hallway, office, dining | 900×48×340 | — | 380 | `7b-auto` | Unified 3-pane gallery triptych wall shadowbox frame (900 x 48 x 340 mm) |
| `decor_photo_frame_tabletop` | `desk` | bedroom, living, office | 164×110×214 | `easel_hinge` | 240 | `7b-auto` | Standing tabletop 5x7 oak (#AD7F4C) desk photo frame tilted back 12 deg (164 x 110 x 214 mm) |
| `decor_wall_clock_schoolhouse` | `wall` | kitchen, office, living, hallway | 340×56×340 | — | 340 | `7b-auto` | Classic round retro schoolhouse wall clock (340 mm dia x 56 mm deep, 16-gon) |
| `decor_wall_clock_sunburst` | `wall` | living, dining, hallway | 520×52×520 | — | 480 | `7b-auto` | Mid-century modern starburst wall clock (520 x 52 x 520 mm) |
| `decor_wall_clock_cuckoo` | `wall` | living, hallway, dining | 260×140×480 | `cuckoo_door_hinge`, `pendulum_pivot` | 780 | `hero-gemini` | Charming Alpine chalet walnut (#633D22) cuckoo wall clock (260 x 140 x 480 mm) |
| `hol_xmas_tree_decorated` | `floor` | living, dining | 1100×1100×1950 | — | 2100 | `hero-gemini` | Full 1.95 m festive Kolmo Christmas tree (1100 x 1100 x 1950 mm, z=0 base) |
| `hol_xmas_tree_bare` | `floor` | living, porch | 1040×1040×1850 | — | 920 | `7b-auto` | Unadorned 1.85 m indoor holiday pine tree ready for decorating (1040 x 1040 x 1850 mm) |
| `hol_xmas_tree_tabletop` | `table` | living, office, bedroom, dining | 280×280×520 | — | 640 | `7b-auto` | Charming 520 mm tabletop mini Christmas tree (280 x 280 x 520 mm) |
| `hol_gift_box_large` | `floor` | living, bedroom | 340×340×320 | — | 280 | `7b-auto` | Large festive holiday wrapped gift box seated at z=0 (340 x 340 x 320 mm) |
| `hol_gift_box_tall` | `floor` | living, bedroom | 240×240×390 | — | 280 | `7b-auto` | Tall wrapped holiday present box seated at z=0 (240 x 240 x 390 mm) |
| `hol_gift_box_cluster_3` | `floor` | living, bedroom | 560×440×340 | — | 620 | `7b-auto` | Ready-to-drop under-tree cluster of 3 wrapped holiday gift boxes all seated at z=0 (560 x 440 x 340 mm... |
| `hol_wreath_holiday` | `wall` | living, hallway, porch | 480×110×520 | — | 560 | `7b-auto` | Thick evergreen holiday entry/wall wreath (480 x 110 x 520 mm) |
| `hol_stocking_mantel` | `wall` | living, bedroom | 220×74×440 | — | 320 | `7b-auto` | Plush knit fireplace holiday stocking (220 x 74 x 440 mm) |
| `hol_nutcracker_soldier` | `shelf` | living, dining, hallway | 120×114×380 | `jaw_hinge` | 620 | `7b-auto` | Classic painted birch (#D6B07E) toy nutcracker soldier figurine (120 x 114 x 380 mm) |
| `hol_snowman_tabletop` | `table` | living, dining, office | 180×180×320 | — | 460 | `7b-auto` | Charming tabletop winter snowman figurine (180 x 180 x 320 mm, 12-gon facets) |
| `hol_menorah_brass` | `table` | living, dining | 310×96×280 | — | 580 | `7b-auto` | Classic nine-branched brass (#DBAE4E) candelabra menorah (310 x 96 x 280 mm) |
| `hol_pumpkin_whole` | `table` | porch, living, dining, kitchen | 280×280×250 | — | 480 | `7b-auto` | Chunky harvest autumn pumpkin seated flat at z=0 (280 x 280 x 250 mm) |
| `hol_jack_o_lantern` | `floor` | porch, living, dining | 280×280×260 | `lid_lift` | 780 | `hero-gemini` | Hollowed carved Halloween jack-o-lantern pumpkin (280 x 280 x 260 mm) |
| `hol_pumpkin_trio_cluster` | `floor` | porch, living, dining | 480×360×260 | — | 860 | `7b-auto` | Autumn porch and hearth trio of 3 nestled ribbed pumpkins all resting at z=0 (480 x 360 x 260 mm overall) |
| `hol_skull_decor` | `shelf` | living, bedroom, office, studio | 160×210×190 | — | 520 | `7b-auto` | Chunky faceted Kolmo decorative ivory ceramic (#EAE3D2) shelf skull (160 x 210 x 190 mm, 12-gon) |
| `decor_candle_pillar_trio` | `table` | living, dining, bedroom, bathroom | 200×200×240 | — | 420 | `7b-auto` | Cozy cluster of 3 staggered-height pillar candles (12-gon cream matte plastic #F4EDE0 wax, heights 200... |
| `decor_candlestick_brass` | `table` | dining, living, bedroom | 134×114×310 | — | 380 | `7b-auto` | Classic turned brass (#D9AC4C) chamber candlestick holder (134 x 114 x 310 mm, 12-gon) |
| `decor_candelabra_3arm` | `table` | dining, living | 310×120×360 | — | 720 | `hero-gemini` | Ornate 3-branch tabletop candelabra (310 x 120 x 360 mm, 12-gon) |
| `decor_incense_burner_boat` | `shelf` | bedroom, living, studio, bathroom | 250×48×86 | — | 220 | `7b-auto` | Curved canoe-shaped walnut (#643F24) incense ash-catcher boat (250 x 48 x 24 mm at z=0) with carved ce... |
| `decor_incense_censer_ceramic` | `shelf` | living, bedroom, studio | 134×134×154 | `lid_lift` | 440 | `7b-auto` | Chunky tripod glazed teal ceramic (#347B7E) incense burner censer bowl (134 mm dia x 154 mm, 12-gon) |
| `decor_figurine_lucky_cat` | `shelf` | living, kitchen, office, dining | 132×120×214 | `paw_wave_hinge` | 680 | `hero-gemini` | Glazed white ceramic (#F5F3EE) seated beckoning lucky-cat shelf figurine (132 x 120 x 214 mm, 12-gon) |
| `decor_figurine_ceramic_owl` | `shelf` | living, bedroom, office | 124×118×204 | — | 420 | `7b-auto` | Plump retro 1970s glazed ceramic (#7B9C86 celadon green with #EFE7D4 cream breast) shelf owl figurine... |
| `decor_figurine_ceramic_frog` | `shelf` | living, bathroom, kitchen, office | 144×152×140 | — | 440 | `7b-auto` | Glossy emerald ceramic (#368A57) seated decorative frog figurine (144 x 152 x 140 mm, 12-gon) perched... |
| `decor_figurine_matryoshka_set` | `shelf` | living, bedroom, office | 270×84×176 | — | 560 | `7b-auto` | Graduated shelf lineup of 4 painted glossy_plastic-varnished birch nesting dolls standing side by side... |
| `decor_vase_ceramic_tall` | `table` | living, dining, hallway | 196×196×360 | — | 340 | `7b-auto` | Sculptural cobalt-blue glazed ceramic (#26548C) amphora table vase (196 mm dia x 360 mm, 16-gon) |
| `decor_vase_bud_flower` | `table` | dining, kitchen, bedroom, living | 126×126×274 | — | 440 | `7b-auto` | Small cream ceramic (#F4EFE5) fluted bud vase (96 mm dia x 154 mm, hollowed) holding 3 chunky low-poly... |
| `decor_music_box_hinged` | `table` | bedroom, living | 164×122×98 | `lid_hinge` | 420 | `7b-auto` | Heirloom walnut (#633E22) tabletop wind-up music box (164 x 122 x 98 mm) |
| `decor_toy_locomotive` | `shelf` | bedroom, living | 98×240×134 | — | 420 | `7b-auto` | Nostalgic chunky toy steam locomotive engine (98 x 240 x 134 mm) |
| `decor_toy_stacking_rings` | `floor` | bedroom, living | 138×138×224 | — | 380 | `7b-auto` | Classic nursery rainbow ring-stacker toy (138 mm dia x 224 mm, 12-gon) |

## 4. Musical Instruments & Studio Gear (`musical_instruments` — 58 items)

Full 5-piece acoustic drum kit + standalone drums/cymbals/throne, upright & baby grand pianos with hinged fallboards/lids, electric/acoustic/classical/bass guitars, tube amps & pedalboard, 61-key synthesizer on X-stand & beat sampler, violin/cello/double bass/banjo, trumpet/sax/trombone/French horn/tuba/accordion, tambourine & cajon, DJ decks & battle rig, stage/desk/vintage mics, studio monitors, PA speaker, orchestra/folding music stands, mixer, and reel-to-reel tape deck.

| ID | Mount | Room Roles | Dims (mm) | Joints | Tris | Tier | Brief Summary |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `inst_drum_kit_5pc` | `floor` | studio, living, bedroom | 1850×1550×1320 | — | 2450 | `hero-gemini` | Complete stage-ready 5-piece acoustic drum kit seated squarely on a 12 mm thick dark charcoal fabric (... |
| `inst_drum_kick_22` | `floor` | studio, living | 640×580×640 | `beater_hinge` | 620 | `7b-auto` | Standalone 22-inch acoustic bass kick drum (640 x 580 x 640 mm, 16-gon) |
| `inst_drum_snare_stand` | `floor` | studio, living, bedroom | 460×460×820 | — | 520 | `7b-auto` | 14-inch chrome (#D6DBE1) acoustic snare drum mounted on a tripod concert basket stand (460 x 460 x 820... |
| `inst_drum_floor_tom` | `floor` | studio, living | 480×480×620 | — | 440 | `7b-auto` | Standalone 16-inch acoustic floor tom drum (480 x 480 x 620 mm, 16-gon) |
| `inst_drum_rack_tom_pair` | `floor` | studio | 640×480×1040 | — | 660 | `7b-auto` | Paired 10-inch and 12-inch ruby glossy_plastic (#B8292F) rack toms mounted side by side on a double tr... |
| `inst_cymbal_hihat_stand` | `floor` | studio, living | 460×460×1020 | `pedal_hinge` | 480 | `7b-auto` | Acoustic hi-hat cymbal stand (460 x 460 x 1020 mm, 16-gon) |
| `inst_cymbal_crash_stand` | `floor` | studio, living | 520×520×1260 | — | 380 | `7b-auto` | 16-inch acoustic crash cymbal on a straight chrome (#D4D9DF) tripod stand (520 x 520 x 1260 mm, 16-gon) |
| `inst_cymbal_ride_boom` | `floor` | studio | 680×540×1340 | — | 440 | `7b-auto` | 20-inch heavy acoustic ride cymbal mounted on an angled chrome (#D4D9DF) counterweight boom stand (680... |
| `inst_drum_throne` | `floor` | studio, bedroom | 460×460×540 | `seat_swivel` | 380 | `7b-auto` | Padded drummer throne stool (460 x 460 x 540 mm, 12-gon) |
| `inst_drum_bongo_pair` | `table` | studio, living, bedroom | 420×210×190 | — | 420 | `7b-auto` | Joined pair of acoustic hand bongo drums seated at z=0 (420 x 210 x 190 mm, 12-gon) |
| `inst_drum_djembe` | `floor` | studio, living, bedroom | 320×320×610 | — | 440 | `7b-auto` | Goblet-shaped hand-carved walnut (#664024) African djembe drum standing at z=0 (320 mm dia x 610 mm, 1... |
| `inst_piano_upright` | `floor` | living, studio, dining | 1480×620×1240 | `fallboard_hinge` | 1350 | `hero-gemini` | Classic acoustic walnut (#5C391E) upright piano standing at z=0 (1480 x 620 x 1240 mm) |
| `inst_piano_bench_storage` | `floor` | living, studio, dining | 760×360×490 | `bench_lid_hinge` | 380 | `7b-auto` | Matching duet piano bench with hinged sheet-music storage bay (760 x 360 x 490 mm) |
| `inst_piano_baby_grand` | `floor` | living, studio | 1520×1680×1020 | `lid_hinge`, `fallboard_hinge` | 2150 | `hero-gemini` | Concert-ready ebony glossy_plastic (#191B1F) baby grand piano (1520 x 1680 x 1020 mm closed) |
| `inst_guitar_electric_stand` | `floor` | bedroom, living, studio | 420×360×1040 | — | 760 | `7b-auto` | Classic double-cutaway electric guitar resting upright in a black steel (#24272B) A-frame floor stand... |
| `inst_guitar_electric_v` | `floor` | bedroom, studio, living | 480×380×1100 | — | 640 | `7b-auto` | Angular rock flying-V solid-body electric guitar resting upright on a black steel (#25282D) tripod flo... |
| `inst_guitar_electric_wall` | `wall` | bedroom, living, studio | 340×130×1040 | — | 660 | `7b-auto` | Wall-mounted surf-turquoise glossy_plastic (#3EA8A6) offset solid-body electric guitar suspended clean... |
| `inst_guitar_acoustic_stand` | `floor` | living, bedroom, studio | 430×380×1060 | — | 740 | `7b-auto` | Dreadnought acoustic guitar resting securely in an oak (#A87A46) folding X-cradle floor stand at z=0 (... |
| `inst_guitar_classical_layflat` | `bed` | bedroom, living, studio | 370×990×118 | — | 580 | `7b-auto` | Nylon-string classical acoustic guitar lying flat on its back at z=0 (370 x 990 x 118 mm) for bed or s... |
| `inst_guitar_bass_stand` | `floor` | studio, bedroom, living | 420×360×1190 | — | 700 | `7b-auto` | Long-scale 4-string electric bass guitar resting upright in a tubular black steel (#24272B) floor stan... |
| `inst_guitar_ukulele` | `shelf` | bedroom, living, studio | 210×160×560 | — | 480 | `7b-auto` | Charming soprano ukulele seated upright on a tiny oak (#A97C4A) tabletop cradle stand at z=0 (210 x 16... |
| `inst_guitar_hard_case` | `floor` | studio, bedroom, closet, living | 1080×420×144 | `case_lid_hinge` | 520 | `7b-auto` | Contoured hard-shell guitar flight case lying flat at z=0 (1080 x 420 x 144 mm) |
| `inst_guitar_amp_combo` | `floor` | studio, bedroom, living | 580×280×500 | — | 540 | `7b-auto` | Vintage tweed guitar vacuum-tube combo amplifier standing on 4 rubber feet at z=0 (580 x 280 x 500 mm) |
| `inst_guitar_amp_halfstack` | `floor` | studio, living | 760×380×1080 | — | 760 | `7b-auto` | Stage rock guitar amplifier half-stack seated at z=0 (760 x 380 x 1080 mm) |
| `inst_guitar_pedalboard` | `floor` | studio, bedroom, living | 540×300×104 | — | 620 | `7b-auto` | Sloped black painted_metal (#26292E) slatted guitar effects pedalboard seated at z=0 (540 x 300 x 104... |
| `inst_synth_61key_xstand` | `floor` | studio, bedroom, living | 1020×460×880 | — | 820 | `7b-auto` | Classic 61-key analog synthesizer seated solidly atop a tubular black steel (#24272B) X-frame keyboard... |
| `inst_synth_modular_desktop` | `desk` | studio, office, bedroom | 560×300×114 | — | 620 | `7b-auto` | Angled tabletop analog polysynth groovebox seated at z=0 (560 x 300 x 114 mm) |
| `inst_drum_machine_retro` | `desk` | studio, bedroom, office | 380×320×96 | — | 520 | `7b-auto` | Iconic 1990s hip-hop beat sampler and drum machine (380 x 320 x 96 mm) |
| `inst_keytar_stand` | `floor` | studio, bedroom, living | 940×320×520 | — | 560 | `7b-auto` | Bold 1980s electric-red glossy_plastic (#D93232) shoulder-strap keytar synthesizer resting upright on... |
| `inst_violin_with_bow` | `table` | studio, living, bedroom | 260×620×114 | — | 820 | `hero-gemini` | Sculpted amber-walnut (#9C5422) violin and companion bow resting on a low walnut-and-burgundy velvet (... |
| `inst_cello_stand` | `floor` | studio, living | 480×420×1280 | — | 980 | `hero-gemini` | Full-size acoustic walnut (#944D1E) orchestral cello standing upright in a black steel (#24272B) floor... |
| `inst_upright_double_bass` | `floor` | studio, living | 680×540×1880 | — | 1250 | `hero-gemini` | Towering jazz acoustic upright double bass seated in a heavy rubber-padded steel (#24272B) floor stand... |
| `inst_banjo_stand` | `floor` | studio, living, porch | 360×340×980 | — | 580 | `7b-auto` | 5-string bluegrass resonator banjo resting upright in a black steel (#25282D) A-frame floor stand at z... |
| `inst_trumpet_stand` | `table` | studio, bedroom, living | 180×180×520 | — | 560 | `7b-auto` | Gleaming brass (#E2B84A) Bb trumpet mounted vertically bell-down on a compact black painted_metal (#24... |
| `inst_saxophone_alto` | `floor` | studio, living | 340×320×740 | — | 980 | `hero-gemini` | Iconic gleaming brass (#E3B748) alto saxophone cradled upright in a folding black steel (#24272B) sax... |
| `inst_trombone_stand` | `floor` | studio, living | 360×360×1180 | `slide_prismatic` | 680 | `7b-auto` | Polished brass (#E2B84A) tenor slide trombone supported upright on a tripod black steel (#24272B) bell... |
| `inst_french_horn_stand` | `table` | studio, living | 360×280×580 | — | 920 | `hero-gemini` | Coiled orchestral brass (#DFB246) double French horn resting in a walnut (#664125) felt-lined tabletop... |
| `inst_tuba_upright` | `floor` | studio, living | 520×460×1020 | — | 1150 | `hero-gemini` | Chunky concert brass (#DFB246) upright tuba standing boldly bell-up on its broad flat-trimmed bottom b... |
| `inst_accordion_piano` | `table` | studio, living, bedroom | 440×220×420 | — | 780 | `hero-gemini` | Classic vintage red pearl-glossy_plastic (#C82E2C) piano accordion seated upright on 4 rubber feet at... |
| `inst_tambourine` | `table` | studio, living, bedroom | 260×260×56 | — | 380 | `7b-auto` | Chunky birch (#D9B582) frame acoustic tambourine lying flat at z=0 (260 mm dia x 56 mm, 16-gon) |
| `inst_cajon_acoustic` | `floor` | studio, living, bedroom | 310×310×490 | — | 280 | `7b-auto` | Seated acoustic percussion box cajon standing on 4 rubber (#23262A) feet at z=0 (310 x 310 x 490 mm) |
| `inst_maracas_pair` | `table` | studio, living, bedroom | 220×170×92 | — | 340 | `7b-auto` | Festive pair of painted acoustic maracas resting side by side at z=0 (220 x 170 x 92 mm combined, 12-gon) |
| `inst_xylophone_concert` | `table` | studio, bedroom, living | 620×320×120 | — | 520 | `7b-auto` | Tabletop trapezoidal birch (#D6B27E) concert xylophone (620 x 320 x 120 mm) |
| `inst_metronome_pyramid` | `table` | studio, living, bedroom | 116×116×224 | `pendulum_pivot` | 340 | `7b-auto` | Classic pyramidal walnut (#633D22) mechanical clockwork metronome seated at z=0 (116 x 116 x 224 mm) |
| `inst_dj_turntable_deck` | `table` | studio, living, bedroom | 450×356×146 | `pitch_fader_slide` | 660 | `7b-auto` | Club-standard heavy direct-drive DJ turntable deck (450 x 356 x 146 mm) |
| `inst_dj_mixer_2ch` | `table` | studio, living | 260×356×112 | `crossfader_slide` | 560 | `7b-auto` | Pro 2-channel club DJ battle mixer (260 x 356 x 112 mm) |
| `inst_dj_rig_dual_console` | `floor` | studio, living | 1360×520×940 | `crossfader_slide` | 1650 | `hero-gemini` | Complete twin-turntable DJ battle console mounted inside an aluminium-trimmed black plastic (#22252A)... |
| `inst_mic_boom_stand` | `floor` | studio, living, bedroom | 640×640×1560 | `boom_tilt_hinge` | 480 | `7b-auto` | Stage vocal microphone on a tripod boom stand (640 x 640 x 1560 mm, 12-gon) |
| `inst_mic_condenser_desk` | `desk` | studio, office, bedroom | 180×260×420 | `arm_hinge` | 480 | `7b-auto` | Desktop podcast and vocal broadcast condenser microphone (180 x 260 x 420 mm, 12-gon) |
| `inst_mic_vintage_broadcast` | `floor` | studio, living | 300×300×1480 | — | 420 | `7b-auto` | Iconic 1950s vintage ribbed chrome (#D8DDE3) bullet vocal microphone on a straight floor stand (300 x... |
| `inst_studio_monitor_speaker` | `desk` | studio, office, bedroom | 230×280×350 | — | 380 | `7b-auto` | Single nearfield studio reference monitor speaker seated on a 16 mm dark foam (#2B2E34) isolation pad... |
| `inst_studio_monitor_pair_stands` | `floor` | studio, living | 960×340×1180 | — | 760 | `7b-auto` | Matched stereo pair of studio reference monitors mounted atop tall black steel (#26292E) triangular-ba... |
| `inst_pa_speaker_tripod` | `floor` | studio, living | 720×720×1720 | — | 520 | `7b-auto` | Rugged live-sound trapezoidal PA loudspeaker mounted high on a heavy steel (#24272B) tripod floor stan... |
| `inst_music_stand_orchestra` | `floor` | studio, living, bedroom | 490×420×1180 | `desk_tilt_hinge` | 400 | `7b-auto` | Classic black painted_metal (#24272B) orchestra conductor sheet-music stand (490 x 420 x 1180 mm) |
| `inst_music_stand_folding` | `floor` | studio, bedroom, living | 440×380×1120 | `desk_tilt_hinge` | 420 | `7b-auto` | Lightweight chrome (#D4D9DF) folding practice music stand (440 x 380 x 1120 mm) |
| `inst_audio_mixer_8ch` | `desk` | studio, office | 460×380×118 | — | 660 | `7b-auto` | Tabletop 8-channel analog studio recording mixer console seated at z=0 (460 x 380 x 118 mm) |
| `inst_reel_to_reel_recorder` | `table` | studio, living | 440×240×480 | — | 720 | `7b-auto` | Vintage upright studio reel-to-reel analog tape deck standing on rubber feet at z=0 (440 x 240 x 480 mm) |
| `inst_guitar_rack_3slot` | `floor` | studio, bedroom, living | 620×420×740 | — | 440 | `7b-auto` | Open 3-slot multi-guitar studio floor rack seated at z=0 (620 x 420 x 740 mm) |
