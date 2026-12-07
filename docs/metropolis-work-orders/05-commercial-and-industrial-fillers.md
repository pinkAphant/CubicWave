# Metropolis Work Orders 05 — Commercial, Civic & Industrial Interior Fillers

Concrete, zero-filler procedural `sand3d` 1.7.0 asset catalog built to populate enterable
commercial storefronts, diners, neighborhood service shops, auto-repair bays, and heavy
industrial warehouses across the CubicWave metropolis. Every asset follows the **Kolmo**
low-to-medium-poly CAD aesthetic (crisp silhouettes, integer-millimetre SI bounds, floor
contact at `z = 0`, minimum 10 mm solid detail to clear the 8 mm anti-wafer gate) and
enforces **NO FAKE DOORS** — every operable door, cooler leaf, porthole, sliding drawer,
vault blast door, lift carriage, and dock leveler declares real KHR3 physics joints.

## Catalog Summary

- **Total unique work-order items:** `238` (verified **0** collisions with all 411 existing IDs in `sand3d/queue.json`)
- **Placement classes:** `223` `metric` props/fixtures, `15` `c12` 3 m lattice-snapping bays
- **Generation tiers:** `175` `7b-auto` (local 7B <= 4 retries) · `63` `hero-gemini` (complex multi-joint / curved hero equipment)
- **Articulated assets (NO FAKE DOORS):** `112` items declaring `176` total `revolute` / `prismatic` KHR3 joints
- **Mount surfaces:** floor `169`, countertop `26`, wall `22`, shelf `15`, ceiling `6`
- **Machine-readable queue:** `docs/metropolis-work-orders/05-commercial-and-industrial-fillers.jsonl`

### Breakdown by Category

| Category | Items | Articulated | C12 Bays | `7b-auto` | `hero-gemini` |
|---|---:|---:|---:|---:|---:|
| `retail_bodega` | 48 | 20 | 1 | 38 | 10 |
| `food_diner_bar` | 50 | 21 | 3 | 35 | 15 |
| `civic_services_office` | 56 | 41 | 3 | 37 | 19 |
| `auto_garage` | 48 | 14 | 0 | 38 | 10 |
| `industrial_warehouse` | 36 | 16 | 8 | 27 | 9 |

## `sand3d` 1.7.0 & KHR3 Furnishing Contract

- **Valid material presets ONLY:** `oak`, `walnut`, `pine`, `birch`, `steel`, `brushed_steel`, `chrome`, `aluminium`, `brass`, `copper`, `painted_metal`, `plastic`, `glossy_plastic`, `rubber`, `glass`, `ceramic`, `fabric`, `velvet`, `leather`, `marble`, `concrete`, `bark`, `leaf`, `moss`, `grass`, `rock`, `soil`, `sand`, `water`, `snow`, `foam`, `light`.
- **Complements existing packs (zero duplicates):** Extends `vice_pack` (`prop_checkout_counter`, `prop_vending_cooler`, `prop_arcade_cabinet`, `vice_jukebox_neon`), `house_props`, `rci_commercial`, `rci_industrial`, `industrial_street`, and `c12_tower_interior` with dedicated domain prefixes (`bodega_`, `diner_`, `bar_`, `laundry_`, `salon_`, `arcade_`, `video_`, `pharma_`, `clinic_`, `bank_`, `post_`, `office_`, `garage_`, `ind_`).
- **C12 3 m snap bays:** `bodega_gondola_aisle_3m`, `diner_range_hood_3m`, `bar_counter_straight_3m`, `diner_walkin_freezer_door`, `bank_teller_counter_3m`, `bank_vault_door_3m`, `office_cubicle_bay_3m`, `ind_pallet_rack_bay_3m`, `ind_pallet_rack_stocked_3m`, `ind_conveyor_straight_3m`, `ind_conveyor_roller_3m`, `ind_conveyor_incline_3m`, `ind_loading_dock_leveler`, `ind_overhead_gantry_3m`, and `ind_security_tool_cage_3m` align cleanly to exact 3000 mm C12 lattice cells.
- **Grabbable dynamic loot props:** Auto-garage spare car parts (tires, rims, car batteries, jerrycans, radiators, mufflers, steering wheels, spark plugs, oil/coolant jugs, alternators, brake rotors, struts, body panels) and lightweight retail/shop items include realistic mass hints in their briefs for KHR3 dynamic rigid-body pickup.

---

## 1. Retail, Bodega & Supermarket (`retail_bodega`)

Corner bodegas, late-night convenience stores, delis, and full supermarket floorplates — built around operable checkout lanes, sliding-drawer registers, hinged glass reach-in coolers, stocked C12 grocery aisle gondolas, deli & produce displays, carts, ice chests, and security gear.

| ID | Class | Surface | Dims (mm) | Joints | Tri | Tier | Room Roles |
|---|---|---|---|---|---:|---|---|
| `bodega_checkout_conveyor` | `metric` | `floor` | `2400x1100x920` | `clerk_cabinet_door` | 1950 | `hero-gemini` | bodega, supermarket |
| `bodega_checkout_express_lane` | `metric` | `floor` | `1400x750x920` | `under_door_l`, `under_door_r` | 1150 | `7b-auto` | bodega, supermarket, deli |
| `bodega_cash_register` | `metric` | `countertop` | `420x440x290` | `cash_drawer_slide` | 850 | `7b-auto` | bodega, supermarket, diner, pharmacy, deli |
| `bodega_barcode_scanner_handheld` | `metric` | `countertop` | `120x180x210` | — | 380 | `7b-auto` | bodega, supermarket, pharmacy, video_rental |
| `bodega_barcode_scanner_flatbed` | `metric` | `countertop` | `360x320x110` | — | 340 | `7b-auto` | bodega, supermarket |
| `bodega_lottery_ticket_rack` | `metric` | `countertop` | `620x340x460` | — | 920 | `7b-auto` | bodega, supermarket |
| `bodega_lottery_play_slip_stand` | `metric` | `floor` | `650x500x1120` | `supply_door` | 820 | `7b-auto` | bodega, supermarket |
| `bodega_slushie_twin_tank` | `metric` | `countertop` | `440x520x780` | `tap_lever_l`, `tap_lever_r` | 1650 | `hero-gemini` | bodega, diner, arcade |
| `bodega_hotdog_roller_grill` | `metric` | `countertop` | `580x480x420` | — | 1100 | `7b-auto` | bodega, diner, arcade |
| `bodega_reachin_cooler_2door` | `metric` | `floor` | `1400x780x2060` | `cooler_door_l`, `cooler_door_r` | 2450 | `hero-gemini` | bodega, supermarket, deli, bar |
| `bodega_reachin_cooler_3door` | `metric` | `floor` | `2100x800x2100` | `cooler_door_l`, `cooler_door_c`, `cooler_door_r` | 3100 | `hero-gemini` | supermarket, bodega |
| `bodega_counter_drink_cooler` | `metric` | `countertop` | `480x500x760` | `mini_cooler_door` | 1150 | `7b-auto` | bodega, diner, cafe, bar |
| `bodega_open_chiller_case` | `metric` | `floor` | `1800x820x1980` | — | 1450 | `7b-auto` | bodega, supermarket, deli, cafe |
| `bodega_gondola_aisle_3m` | `c12` | `floor` | `3000x1100x1800` | — | 2400 | `hero-gemini` | supermarket, bodega, pharmacy |
| `bodega_gondola_aisle_1500` | `metric` | `floor` | `1500x1000x1750` | — | 1450 | `7b-auto` | bodega, supermarket, pharmacy |
| `bodega_gondola_endcap_chips` | `metric` | `floor` | `1100x520x1780` | — | 1250 | `7b-auto` | bodega, supermarket |
| `bodega_gondola_drinks_bay` | `metric` | `floor` | `1500x620x1850` | — | 1350 | `7b-auto` | bodega, supermarket |
| `bodega_deli_counter` | `metric` | `floor` | `2000x960x1280` | `deli_rear_door_l`, `deli_rear_door_r` | 2350 | `hero-gemini` | deli, bodega, supermarket |
| `bodega_deli_meat_slicer` | `metric` | `countertop` | `520x440x400` | `carriage_slide` | 1050 | `7b-auto` | deli, restaurant_kitchen, bodega |
| `bodega_produce_bin_tiered` | `metric` | `floor` | `1800x950x1080` | — | 1350 | `7b-auto` | bodega, supermarket, deli |
| `bodega_produce_wet_rack` | `metric` | `floor` | `1800x860x2050` | — | 1480 | `7b-auto` | supermarket, bodega |
| `bodega_produce_dump_bin` | `metric` | `floor` | `900x900x860` | — | 780 | `7b-auto` | bodega, supermarket |
| `bodega_produce_hanging_scale` | `metric` | `ceiling` | `340x340x680` | — | 620 | `7b-auto` | bodega, supermarket, deli |
| `bodega_shopping_cart` | `metric` | `floor` | `580x1020x980` | `child_seat_flap` | 1780 | `hero-gemini` | supermarket, bodega, lobby |
| `bodega_shopping_cart_corral` | `metric` | `floor` | `660x1780x980` | — | 1950 | `7b-auto` | supermarket, lobby |
| `bodega_hand_basket_stack` | `metric` | `floor` | `480x360x820` | — | 980 | `7b-auto` | bodega, supermarket, pharmacy, video_rental |
| `bodega_hand_basket_single` | `metric` | `floor` | `440x310x230` | `handle_l`, `handle_r` | 640 | `7b-auto` | bodega, supermarket, pharmacy |
| `bodega_ice_chest_merchandiser` | `metric` | `floor` | `1450x780x1060` | `ice_chest_lid` | 1180 | `7b-auto` | bodega, supermarket, lobby |
| `bodega_frozen_coffin_case` | `metric` | `floor` | `2200x1020x920` | — | 1220 | `7b-auto` | supermarket, bodega |
| `bodega_atm_machine` | `metric` | `floor` | `540x660x1520` | `atm_vault_door` | 1580 | `hero-gemini` | bodega, bank, lobby, bar, arcade |
| `bodega_neon_open_sign` | `metric` | `wall` | `680x90x360` | — | 780 | `7b-auto` | bodega, diner, bar, laundromat, salon, arcade, video_rental |
| `bodega_fountain_soda_machine` | `metric` | `countertop` | `680x620x860` | — | 1240 | `7b-auto` | bodega, diner, arcade |
| `bodega_coffee_carafe_station` | `metric` | `floor` | `1200x640x1320` | `cabinet_door_l`, `cabinet_door_r` | 1320 | `7b-auto` | bodega, diner, breakroom |
| `bodega_pizza_warmer_case` | `metric` | `countertop` | `480x480x680` | `warmer_door` | 1150 | `7b-auto` | bodega, diner, arcade |
| `bodega_bakery_bin_case` | `metric` | `floor` | `900x560x1650` | `flap_top`, `flap_mid`, `flap_bot` | 1680 | `hero-gemini` | supermarket, bodega, cafe |
| `bodega_tobacco_overhead_rack` | `metric` | `wall` | `1200x320x1100` | `tobacco_cover_l`, `tobacco_cover_r` | 1180 | `7b-auto` | bodega, supermarket |
| `bodega_impulse_candy_rack` | `metric` | `countertop` | `420x320x380` | — | 640 | `7b-auto` | bodega, supermarket, video_rental |
| `bodega_magazine_tier_rack` | `metric` | `floor` | `1200x460x1550` | — | 1080 | `7b-auto` | bodega, supermarket, lobby |
| `bodega_eas_security_gate` | `metric` | `floor` | `1500x140x1540` | — | 680 | `7b-auto` | supermarket, bodega, pharmacy, video_rental |
| `bodega_convex_security_mirror` | `metric` | `wall` | `520x260x520` | — | 520 | `7b-auto` | bodega, supermarket, pharmacy, garage, warehouse |
| `bodega_wet_floor_cone` | `metric` | `floor` | `310x340x630` | — | 320 | `7b-auto` | bodega, supermarket, diner, laundromat, lobby, clinic, hallway |
| `bodega_price_check_kiosk` | `metric` | `wall` | `240x160x320` | — | 360 | `7b-auto` | supermarket, bodega, pharmacy |
| `bodega_bottle_return_kiosk` | `metric` | `floor` | `860x920x1820` | `bin_service_door` | 1220 | `7b-auto` | supermarket, bodega, lobby |
| `bodega_propane_tank_cage` | `metric` | `floor` | `1120x840x1780` | `cage_door` | 1950 | `hero-gemini` | bodega, garage, warehouse |
| `bodega_stock_uboat_cart` | `metric` | `floor` | `460x1520x1480` | — | 920 | `7b-auto` | supermarket, bodega, stockroom, warehouse |
| `bodega_milk_crate_stack` | `metric` | `floor` | `340x340x1120` | — | 820 | `7b-auto` | bodega, supermarket, stockroom, restaurant_kitchen |
| `bodega_gumball_triple_stand` | `metric` | `floor` | `540x340x1260` | — | 1080 | `7b-auto` | bodega, diner, laundromat, arcade, lobby |
| `bodega_checkout_lane_light` | `metric` | `floor` | `220x220x2150` | — | 440 | `7b-auto` | supermarket, bodega |

## 2. Diner, Cafe, Bar & Commercial Kitchen (`food_diner_bar`)

Front-of-house chrome diners, espresso cafes, and walnut neighborhood bars paired with heavy brushed-steel back-of-house commercial kitchens: pass-through hood dishwashers, walk-in freezer doors with real heavy cam latches, fryers, ranges, prep lines, taps, and pub games.

| ID | Class | Surface | Dims (mm) | Joints | Tri | Tier | Room Roles |
|---|---|---|---|---|---:|---|---|
| `diner_espresso_machine_2group` | `metric` | `countertop` | `740x540x520` | — | 1920 | `hero-gemini` | cafe, diner, bar |
| `diner_coffee_grinder_hopper` | `metric` | `countertop` | `220x340x580` | — | 760 | `7b-auto` | cafe, diner, bar |
| `diner_pastry_display_case` | `metric` | `countertop` | `920x560x660` | `pastry_door_l`, `pastry_door_r` | 1720 | `hero-gemini` | cafe, diner, bodega |
| `diner_bakery_floor_showcase` | `metric` | `floor` | `1500x820x1340` | `case_rear_door_l`, `case_rear_door_r` | 2150 | `hero-gemini` | cafe, diner, deli |
| `diner_commercial_deep_fryer` | `metric` | `floor` | `420x780x1180` | `fryer_control_door` | 1760 | `hero-gemini` | restaurant_kitchen, diner |
| `diner_flattop_griddle` | `metric` | `floor` | `920x760x1020` | — | 1180 | `7b-auto` | restaurant_kitchen, diner |
| `diner_range_hood_3m` | `c12` | `ceiling` | `3000x1200x680` | — | 1120 | `7b-auto` | restaurant_kitchen, diner |
| `diner_range_hood_1800` | `metric` | `ceiling` | `1800x1050x620` | — | 860 | `7b-auto` | restaurant_kitchen, diner, cafe |
| `diner_stainless_prep_table` | `metric` | `floor` | `1800x760x960` | — | 680 | `7b-auto` | restaurant_kitchen, diner, deli, cafe |
| `diner_prep_table_drawer` | `metric` | `floor` | `1200x740x920` | `prep_drawer_slide` | 820 | `7b-auto` | restaurant_kitchen, diner, deli |
| `diner_cold_sandwich_prep` | `metric` | `floor` | `1520x820x1140` | `pan_lid_hinge`, `cold_door_l`, `cold_door_r` | 2050 | `hero-gemini` | restaurant_kitchen, diner, deli, cafe |
| `bar_counter_straight_3m` | `c12` | `floor` | `3000x950x1100` | — | 1820 | `hero-gemini` | bar, diner |
| `bar_counter_corner_l` | `metric` | `floor` | `1200x1200x1100` | — | 1150 | `7b-auto` | bar, diner |
| `bar_counter_flip_gate` | `metric` | `floor` | `900x780x1100` | `bar_flap_lift`, `bar_swing_gate` | 1350 | `hero-gemini` | bar, diner |
| `bar_beer_tap_tower_4` | `metric` | `countertop` | `460x260x440` | — | 980 | `7b-auto` | bar, diner |
| `bar_beer_tap_cobra_2` | `metric` | `countertop` | `240x260x420` | — | 760 | `7b-auto` | bar, cafe |
| `bar_liquor_shelf_rack` | `metric` | `countertop` | `1500x420x440` | — | 1420 | `7b-auto` | bar, diner |
| `bar_back_cabinet_full` | `metric` | `floor` | `1800x560x2240` | `backbar_door_l`, `backbar_door_r` | 2150 | `hero-gemini` | bar, diner |
| `diner_tabletop_jukebox` | `metric` | `countertop` | `320x180x380` | — | 780 | `7b-auto` | diner, bar, cafe |
| `diner_menu_board_wall` | `metric` | `wall` | `1800x120x920` | — | 680 | `7b-auto` | diner, cafe, deli, bodega |
| `diner_chalkboard_aframe` | `metric` | `floor` | `620x540x1080` | `aframe_hinge` | 520 | `7b-auto` | cafe, diner, bar, bodega, salon |
| `diner_condiment_caddy` | `metric` | `countertop` | `240x180x240` | — | 740 | `7b-auto` | diner, bar, cafe |
| `diner_napkin_dispenser` | `metric` | `countertop` | `110x140x190` | — | 280 | `7b-auto` | diner, cafe, bar |
| `diner_commercial_dishwasher` | `metric` | `floor` | `740x760x1520` | `dish_hood_lift` | 1850 | `hero-gemini` | restaurant_kitchen, diner |
| `diner_walkin_freezer_door` | `c12` | `floor` | `3000x280x3000` | `freezer_door_hinge` | 1950 | `hero-gemini` | restaurant_kitchen, diner, supermarket, deli, warehouse |
| `diner_range_6burner_oven` | `metric` | `floor` | `920x840x1460` | `oven_door_hinge` | 2050 | `hero-gemini` | restaurant_kitchen, diner |
| `diner_pizza_deck_oven` | `metric` | `floor` | `1420x1020x1480` | `pizza_door_top`, `pizza_door_bot` | 1980 | `hero-gemini` | restaurant_kitchen, diner |
| `diner_salamander_broiler` | `metric` | `wall` | `900x480x460` | `broiler_rack_slide` | 860 | `7b-auto` | restaurant_kitchen, diner |
| `diner_steam_table_4well` | `metric` | `floor` | `1520x820x1280` | — | 1240 | `7b-auto` | diner, restaurant_kitchen, deli |
| `diner_pass_through_heatlamp` | `metric` | `countertop` | `1800x420x740` | — | 840 | `7b-auto` | restaurant_kitchen, diner |
| `diner_triple_scullery_sink` | `metric` | `floor` | `2200x760x1320` | — | 1680 | `hero-gemini` | restaurant_kitchen, diner, bar |
| `diner_handwash_wall_sink` | `metric` | `wall` | `460x420x560` | — | 620 | `7b-auto` | restaurant_kitchen, diner, clinic, deli |
| `diner_ice_maker_bin` | `metric` | `floor` | `760x740x980` | `ice_bin_door` | 1080 | `7b-auto` | restaurant_kitchen, bar, diner, cafe |
| `diner_reachin_kitchen_fridge` | `metric` | `floor` | `1380x820x2080` | `fridge_door_l`, `fridge_door_r` | 1920 | `hero-gemini` | restaurant_kitchen, diner, deli |
| `diner_sheet_pan_speed_rack` | `metric` | `floor` | `540x680x1780` | — | 1060 | `7b-auto` | restaurant_kitchen, diner, cafe |
| `diner_stand_mixer_20qt` | `metric` | `countertop` | `480x560x840` | `bowl_guard_hinge` | 1240 | `7b-auto` | restaurant_kitchen, cafe, diner |
| `diner_milkshake_mixer` | `metric` | `countertop` | `340x260x500` | — | 820 | `7b-auto` | diner, cafe |
| `diner_swivel_stool_chrome` | `metric` | `floor` | `420x420x760` | `stool_swivel` | 840 | `7b-auto` | diner, cafe, bar |
| `bar_pub_stool_backrest` | `metric` | `floor` | `460x480x1040` | — | 780 | `7b-auto` | bar, diner |
| `bar_hightop_bistro_table` | `metric` | `floor` | `760x760x1060` | — | 620 | `7b-auto` | bar, cafe, diner |
| `bar_back_keg_cooler` | `metric` | `floor` | `1520x640x920` | `keg_door_l`, `keg_door_r` | 1460 | `7b-auto` | bar, diner |
| `bar_overhead_glass_rack` | `metric` | `ceiling` | `1200x440x560` | — | 1020 | `7b-auto` | bar, cafe |
| `bar_dartboard_cabinet` | `metric` | `wall` | `600x140x640` | `dart_door_l`, `dart_door_r` | 1140 | `7b-auto` | bar, arcade |
| `bar_pool_table` | `metric` | `floor` | `2540x1420x810` | — | 2180 | `hero-gemini` | bar, arcade |
| `bar_pool_cue_wall_rack` | `metric` | `wall` | `720x110x1480` | — | 720 | `7b-auto` | bar, arcade |
| `diner_hostess_podium` | `metric` | `floor` | `620x520x1160` | `podium_door` | 940 | `7b-auto` | diner, bar, lobby |
| `diner_tray_return_cabinet` | `metric` | `floor` | `580x560x1140` | `trash_flap`, `bin_door` | 1060 | `7b-auto` | diner, cafe, bodega, breakroom |
| `diner_buss_cart_rolling` | `metric` | `floor` | `880x500x940` | — | 920 | `7b-auto` | diner, restaurant_kitchen, cafe, bar |
| `diner_dry_storage_metro_rack` | `metric` | `floor` | `1220x480x1840` | — | 1160 | `7b-auto` | restaurant_kitchen, stockroom, bodega, warehouse |
| `diner_mop_sink_wringer` | `metric` | `floor` | `980x660x1020` | — | 860 | `7b-auto` | restaurant_kitchen, utility_room, laundromat, warehouse |

## 3. Civic Services, Laundromat, Salon, Arcade, Clinic, Bank & Office (`civic_services_office`)

High-character enterable neighborhood strip and downtown tower interiors: coin-op porthole washers and stacked dryers, swiveling barber chairs and spinning poles, claw cranes and pinball, retro VHS/DVD aisles, pharmacy dispensaries, clinic exam rooms, armored teller lines and circular-bolt bank vault doors, P.O. Box walls, and modular C12 office cubicle/server/photocopier suites.

| ID | Class | Surface | Dims (mm) | Joints | Tri | Tier | Room Roles |
|---|---|---|---|---|---:|---|---|
| `laundry_coin_washer` | `metric` | `floor` | `720x820x1120` | `washer_porthole_door` | 1920 | `hero-gemini` | laundromat, utility_room |
| `laundry_stacked_dryer` | `metric` | `floor` | `800x960x1980` | `dryer_door_top`, `dryer_door_bot` | 2480 | `hero-gemini` | laundromat, utility_room |
| `laundry_folding_table` | `metric` | `floor` | `1800x820x860` | — | 680 | `7b-auto` | laundromat |
| `laundry_coin_changer` | `metric` | `floor` | `460x440x1480` | `changer_service_door` | 1120 | `7b-auto` | laundromat, arcade, lobby |
| `laundry_rolling_wire_cart` | `metric` | `floor` | `680x540x1740` | — | 1120 | `7b-auto` | laundromat |
| `laundry_soap_vending_machine` | `metric` | `wall` | `560x260x880` | `soap_reload_door` | 940 | `7b-auto` | laundromat |
| `laundry_waiting_bench` | `metric` | `floor` | `1680x560x780` | — | 880 | `7b-auto` | laundromat, clinic, lobby, post_office |
| `salon_barber_chair` | `metric` | `floor` | `700x1020x1140` | `chair_swivel` | 2180 | `hero-gemini` | barbershop, salon |
| `salon_barber_pole` | `metric` | `wall` | `260x320x920` | `pole_spin` | 1460 | `hero-gemini` | barbershop, salon |
| `salon_mirror_station` | `metric` | `wall` | `920x440x1880` | `tool_drawer_slide` | 1160 | `7b-auto` | barbershop, salon |
| `salon_shampoo_wash_chair` | `metric` | `floor` | `660x1280x960` | — | 1620 | `hero-gemini` | salon, barbershop |
| `salon_hooded_dryer_chair` | `metric` | `floor` | `660x940x1480` | `dryer_hood_tilt` | 1180 | `7b-auto` | salon |
| `salon_towel_warmer_cabinet` | `metric` | `countertop` | `450x340x360` | `warmer_door` | 780 | `7b-auto` | barbershop, salon, clinic |
| `arcade_claw_crane` | `metric` | `floor` | `820x840x1940` | `prize_chute_flap`, `coin_service_door` | 2450 | `hero-gemini` | arcade, bodega, diner, lobby |
| `arcade_pinball_cabinet` | `metric` | `floor` | `720x1340x1880` | `coin_door`, `plunger_slide` | 2480 | `hero-gemini` | arcade, bar, diner |
| `arcade_racing_sitdown` | `metric` | `floor` | `880x1680x1740` | `wheel_steer` | 2350 | `hero-gemini` | arcade |
| `arcade_air_hockey_table` | `metric` | `floor` | `1240x2240x1520` | — | 1720 | `hero-gemini` | arcade, bar |
| `arcade_skeeball_lane` | `metric` | `floor` | `820x2900x2060` | — | 2050 | `hero-gemini` | arcade |
| `arcade_ticket_counter_case` | `metric` | `floor` | `1800x680x1020` | `prize_door_l`, `prize_door_r` | 1520 | `7b-auto` | arcade, lobby |
| `video_vhs_aisle_rack` | `metric` | `floor` | `1500x660x1640` | — | 1580 | `7b-auto` | video_rental, bodega |
| `video_new_release_wall` | `metric` | `floor` | `1800x340x2050` | — | 1460 | `7b-auto` | video_rental |
| `video_tape_return_drop` | `metric` | `floor` | `580x560x1180` | `drop_flap`, `retrieval_door` | 1020 | `7b-auto` | video_rental, lobby |
| `pharma_counter_bay` | `metric` | `floor` | `2400x820x1360` | `staff_swing_gate`, `rx_drawer_slide` | 1950 | `hero-gemini` | pharmacy, clinic |
| `pharma_pill_dispensary_rack` | `metric` | `floor` | `1200x440x2100` | — | 1480 | `7b-auto` | pharmacy, clinic |
| `pharma_narcotics_safe_cabinet` | `metric` | `wall` | `720x340x920` | `safe_door_l`, `safe_door_r` | 1060 | `7b-auto` | pharmacy, clinic |
| `clinic_exam_table` | `metric` | `floor` | `740x1520x880` | `step_slide`, `exam_drawer_1`, `exam_drawer_2`, `exam_drawer_3` | 2120 | `hero-gemini` | clinic |
| `clinic_privacy_screen` | `metric` | `floor` | `1860x420x1780` | `panel_fold_l`, `panel_fold_r` | 1160 | `7b-auto` | clinic, pharmacy |
| `clinic_iv_drip_stand` | `metric` | `floor` | `540x540x1980` | — | 780 | `7b-auto` | clinic |
| `clinic_medical_crash_cart` | `metric` | `floor` | `740x540x1080` | `crash_drawer_1`, `crash_drawer_2`, `crash_drawer_3`, `crash_drawer_4` | 2080 | `hero-gemini` | clinic |
| `clinic_autoclave_sterilizer` | `metric` | `countertop` | `460x560x400` | `autoclave_door` | 960 | `7b-auto` | clinic, pharmacy |
| `clinic_eyechart_lightbox` | `metric` | `wall` | `340x110x680` | — | 460 | `7b-auto` | clinic |
| `clinic_doctor_stool` | `metric` | `floor` | `480x480x560` | `stool_swivel` | 760 | `7b-auto` | clinic, pharmacy, salon |
| `clinic_biohazard_bin` | `metric` | `floor` | `400x380x620` | `bio_lid_hinge` | 660 | `7b-auto` | clinic, pharmacy |
| `bank_teller_counter_3m` | `c12` | `floor` | `3000x960x2150` | `teller_drawer_l`, `teller_drawer_r` | 2380 | `hero-gemini` | bank |
| `bank_vault_door_3m` | `c12` | `floor` | `3000x560x3000` | `vault_door_hinge`, `vault_wheel_spin` | 3180 | `hero-gemini` | bank |
| `bank_safety_deposit_wall` | `metric` | `floor` | `1200x580x2000` | `box_door_upper`, `box_door_lower` | 1520 | `7b-auto` | bank |
| `bank_stanchion_rope_pair` | `metric` | `floor` | `1600x320x960` | — | 740 | `7b-auto` | bank, lobby, arcade, bar |
| `bank_check_writing_kiosk` | `metric` | `floor` | `1200x620x1120` | `kiosk_base_door` | 980 | `7b-auto` | bank, post_office, lobby |
| `post_po_box_bank` | `metric` | `floor` | `1200x420x1620` | `po_door_a`, `po_door_b` | 1760 | `hero-gemini` | post_office, lobby, office |
| `post_parcel_drop_cabinet` | `metric` | `floor` | `680x640x1340` | `parcel_hopper_flap`, `clerk_access_door` | 1160 | `7b-auto` | post_office, lobby, office |
| `office_cubicle_panel_1500` | `metric` | `floor` | `1500x80x1520` | — | 440 | `7b-auto` | office |
| `office_cubicle_bay_3m` | `c12` | `floor` | `3000x1600x1560` | `overhead_bin_flap`, `pedestal_drawer` | 2020 | `hero-gemini` | office |
| `office_water_cooler` | `metric` | `floor` | `340x360x1360` | `cooler_base_door` | 1020 | `7b-auto` | office, breakroom, clinic, bank, lobby, garage |
| `office_photocopier_mfp` | `metric` | `floor` | `880x680x1140` | `scanner_lid_hinge`, `paper_tray_1`, `paper_tray_2` | 2120 | `hero-gemini` | office, bank, post_office, clinic |
| `office_conference_table` | `metric` | `floor` | `3000x1200x760` | `cable_hatch_hinge` | 1060 | `7b-auto` | conference, office, bank |
| `office_whiteboard_wall` | `metric` | `wall` | `1800x90x1200` | — | 480 | `7b-auto` | office, conference, clinic, warehouse |
| `office_whiteboard_rolling` | `metric` | `floor` | `1340x560x1840` | `board_flip_hinge` | 920 | `7b-auto` | office, conference, warehouse |
| `office_server_rack_42u` | `metric` | `floor` | `640x1020x2060` | `rack_mesh_door` | 2380 | `hero-gemini` | server_room, office, utility_room, bank |
| `office_breakroom_coffee_station` | `metric` | `floor` | `1500x660x1420` | `break_door_l`, `break_door_r` | 1460 | `7b-auto` | breakroom, office, lobby, clinic |
| `office_mail_sorter_table` | `metric` | `floor` | `1500x660x1680` | `mail_door_l`, `mail_door_r` | 1380 | `7b-auto` | office, post_office, bank |
| `office_lateral_file_cabinet` | `metric` | `floor` | `920x480x1040` | `lat_drawer_top`, `lat_drawer_mid`, `lat_drawer_bot` | 1240 | `7b-auto` | office, clinic, bank, post_office |
| `office_reception_desk` | `metric` | `floor` | `2200x900x1140` | `recep_drawer_slide` | 1360 | `7b-auto` | lobby, office, clinic, salon |
| `office_paper_shredder` | `metric` | `floor` | `420x320x680` | `shred_bin_slide` | 740 | `7b-auto` | office, bank, clinic |
| `office_coat_locker_bank` | `metric` | `floor` | `900x480x1860` | `coat_door_l`, `coat_door_r` | 1140 | `7b-auto` | office, breakroom, clinic, hallway |
| `arcade_token_kiosk` | `metric` | `floor` | `620x520x1680` | `kiosk_vault_door` | 1340 | `7b-auto` | arcade, lobby |
| `clinic_glove_sanitizer_wall` | `metric` | `wall` | `480x130x420` | — | 520 | `7b-auto` | clinic, pharmacy, restaurant_kitchen |

## 4. Auto-Garage, Workshop & Lootable Car Parts (`auto_garage`)

Roadside repair bays and salvage workshops built for tactile mechanical play: prismatic 2-post hydraulic car lifts, engine hoists, 5-joint red rolling mechanic tool chests, welding carts, air compressors, shop presses, tire machines, and a complete set of grabbable spare car parts (tires, alloy/steel rims, batteries, jerrycans, radiators, mufflers, steering wheels, spark plugs, motor oil, coolant, alternators, brake rotors, coilovers, and salvage body panels).

| ID | Class | Surface | Dims (mm) | Joints | Tri | Tier | Room Roles |
|---|---|---|---|---|---:|---|---|
| `garage_car_lift_2post` | `metric` | `floor` | `3360x1100x3620` | `lift_carriage_l`, `lift_carriage_r` | 3150 | `hero-gemini` | garage, workshop |
| `garage_engine_hoist` | `metric` | `floor` | `1060x1680x1640` | `boom_lift_hinge` | 2050 | `hero-gemini` | garage, workshop |
| `garage_tool_chest_rolling` | `metric` | `floor` | `860x520x1340` | `chest_top_lid`, `tool_drawer_1`, `tool_drawer_2`, `tool_drawer_3`, `tool_drawer_4` | 2480 | `hero-gemini` | garage, workshop, warehouse |
| `garage_tool_cart_2drawer` | `metric` | `floor` | `780x460x960` | `cart_top_lid`, `cart_drawer_1`, `cart_drawer_2` | 1460 | `7b-auto` | garage, workshop |
| `garage_welding_cart_tanks` | `metric` | `floor` | `760x960x1460` | — | 1980 | `hero-gemini` | garage, workshop, warehouse |
| `garage_air_compressor_60gal` | `metric` | `floor` | `640x640x1680` | — | 1820 | `hero-gemini` | garage, workshop, utility_room |
| `garage_air_compressor_pancake` | `metric` | `floor` | `680x420x580` | — | 1060 | `7b-auto` | garage, workshop |
| `garage_bench_vise` | `metric` | `countertop` | `200x420x220` | `vise_jaw_slide` | 940 | `7b-auto` | garage, workshop |
| `garage_drill_press` | `metric` | `floor` | `420x680x1640` | `belt_guard_lid` | 1920 | `hero-gemini` | garage, workshop |
| `garage_table_saw` | `metric` | `floor` | `1120x860x940` | `saw_motor_door`, `rip_fence_slide` | 1980 | `hero-gemini` | workshop, garage |
| `garage_oil_drain_pan_low` | `metric` | `floor` | `580x960x180` | — | 640 | `7b-auto` | garage, workshop |
| `garage_oil_drain_caddy` | `metric` | `floor` | `520x520x1420` | — | 860 | `7b-auto` | garage, workshop |
| `garage_tire_rack_floor` | `metric` | `floor` | `1800x580x1720` | — | 1720 | `7b-auto` | garage, workshop, warehouse |
| `garage_tire_rack_wall` | `metric` | `wall` | `1320x560x620` | — | 1180 | `7b-auto` | garage, workshop |
| `garage_spare_tire_offroad` | `metric` | `floor` | `740x280x740` | — | 920 | `7b-auto` | garage, workshop, warehouse |
| `garage_spare_tire_street` | `metric` | `floor` | `640x220x640` | — | 680 | `7b-auto` | garage, workshop, warehouse |
| `garage_wheel_rim_alloy` | `metric` | `shelf` | `460x210x460` | — | 820 | `7b-auto` | garage, workshop |
| `garage_wheel_rim_steel` | `metric` | `shelf` | `420x180x420` | — | 660 | `7b-auto` | garage, workshop |
| `garage_car_battery` | `metric` | `shelf` | `280x180x220` | — | 520 | `7b-auto` | garage, workshop, warehouse |
| `garage_jerrycan_red` | `metric` | `floor` | `340x170x470` | `spout_cap_hinge` | 780 | `7b-auto` | garage, workshop, warehouse |
| `garage_jerrycan_diesel` | `metric` | `floor` | `350x200x440` | — | 560 | `7b-auto` | garage, workshop, warehouse |
| `garage_spare_radiator` | `metric` | `shelf` | `720x110x460` | — | 740 | `7b-auto` | garage, workshop |
| `garage_spare_muffler` | `metric` | `shelf` | `860x240x180` | — | 660 | `7b-auto` | garage, workshop |
| `garage_steering_wheel_sport` | `metric` | `shelf` | `360x120x360` | — | 720 | `7b-auto` | garage, workshop |
| `garage_steering_wheel_truck` | `metric` | `shelf` | `440x130x440` | — | 680 | `7b-auto` | garage, workshop, warehouse |
| `garage_spark_plug_box` | `metric` | `shelf` | `180x120x100` | — | 540 | `7b-auto` | garage, workshop, bodega |
| `garage_oil_jug_5qt` | `metric` | `shelf` | `220x120x310` | — | 460 | `7b-auto` | garage, workshop, bodega |
| `garage_oil_bottles_pack` | `metric` | `shelf` | `320x220x240` | — | 780 | `7b-auto` | garage, workshop, bodega |
| `garage_coolant_jug` | `metric` | `shelf` | `190x120x300` | — | 440 | `7b-auto` | garage, workshop, bodega |
| `garage_floor_jack` | `metric` | `floor` | `380x740x1180` | `jack_arm_hinge` | 1240 | `7b-auto` | garage, workshop |
| `garage_jack_stand_pair` | `metric` | `floor` | `480x240x380` | — | 680 | `7b-auto` | garage, workshop |
| `garage_wheel_balancer` | `metric` | `floor` | `1080x920x1440` | `balancer_hood_hinge` | 1950 | `hero-gemini` | garage, workshop |
| `garage_tire_changer` | `metric` | `floor` | `980x1060x1820` | `bead_breaker_hinge` | 2120 | `hero-gemini` | garage, workshop |
| `garage_mechanic_creeper` | `metric` | `floor` | `440x1020x110` | — | 640 | `7b-auto` | garage, workshop |
| `garage_parts_washer_tank` | `metric` | `floor` | `780x560x940` | `washer_lid_hinge` | 1080 | `7b-auto` | garage, workshop |
| `garage_battery_charger_cart` | `metric` | `floor` | `420x440x920` | — | 880 | `7b-auto` | garage, workshop |
| `garage_bench_grinder_stand` | `metric` | `floor` | `480x440x1140` | — | 1040 | `7b-auto` | garage, workshop |
| `garage_hydraulic_shop_press` | `metric` | `floor` | `820x620x1860` | `press_ram_slide` | 1340 | `7b-auto` | garage, workshop |
| `garage_engine_stand_v8` | `metric` | `floor` | `880x1020x1180` | — | 2240 | `hero-gemini` | garage, workshop |
| `garage_spare_alternator` | `metric` | `shelf` | `190x180x180` | — | 580 | `7b-auto` | garage, workshop |
| `garage_spare_brake_rotor` | `metric` | `shelf` | `340x140x340` | — | 660 | `7b-auto` | garage, workshop |
| `garage_spare_coilover_strut` | `metric` | `shelf` | `160x160x580` | — | 760 | `7b-auto` | garage, workshop |
| `garage_spare_car_hood` | `metric` | `floor` | `1480x1260x120` | — | 520 | `7b-auto` | garage, workshop, warehouse |
| `garage_spare_car_bumper` | `metric` | `floor` | `1740x440x420` | — | 680 | `7b-auto` | garage, workshop, warehouse |
| `garage_pegboard_tool_wall` | `metric` | `wall` | `1220x120x880` | — | 1160 | `7b-auto` | garage, workshop |
| `garage_hose_reel_ceiling` | `metric` | `ceiling` | `460x260x520` | — | 780 | `7b-auto` | garage, workshop, warehouse |
| `garage_obd_diagnostic_cart` | `metric` | `floor` | `660x540x1280` | `diag_drawer_slide` | 1240 | `7b-auto` | garage, workshop |
| `garage_spray_cans_tray` | `metric` | `shelf` | `360x180x230` | — | 640 | `7b-auto` | garage, workshop, warehouse |

## 5. Industrial Warehouse, Loading Dock & Plant (`industrial_warehouse`)

Heavy logistics bays, distribution floors, and utility plants anchored by C12 3 m pallet racking, loaded freight pallets, modular straight/roller/turn/incline conveyor belts, hinged 480V switchgear, steam boilers, diesel backup generators, electric forklifts and charging docks, hydraulic dock levelers, and OSHA safety-yellow hazmat cabinets.

| ID | Class | Surface | Dims (mm) | Joints | Tri | Tier | Room Roles |
|---|---|---|---|---|---:|---|---|
| `ind_pallet_rack_bay_3m` | `c12` | `floor` | `3000x1100x3600` | — | 1680 | `7b-auto` | warehouse, stockroom, loading_dock |
| `ind_pallet_rack_stocked_3m` | `c12` | `floor` | `3000x1120x3600` | — | 2480 | `hero-gemini` | warehouse, stockroom |
| `ind_pallet_loaded_boxes` | `metric` | `floor` | `1200x1000x1240` | — | 980 | `7b-auto` | warehouse, loading_dock, stockroom, garage |
| `ind_pallet_loaded_drums` | `metric` | `floor` | `1200x1200x1040` | — | 1240 | `7b-auto` | warehouse, loading_dock, garage, utility_room |
| `ind_pallet_loaded_sacks` | `metric` | `floor` | `1200x1000x960` | — | 920 | `7b-auto` | warehouse, loading_dock, garage |
| `ind_pallet_loaded_pipes` | `metric` | `floor` | `1800x1000x740` | — | 1020 | `7b-auto` | warehouse, loading_dock, workshop |
| `ind_conveyor_straight_3m` | `c12` | `floor` | `3000x820x840` | — | 1120 | `7b-auto` | warehouse, loading_dock |
| `ind_conveyor_roller_3m` | `c12` | `floor` | `3000x780x820` | — | 1540 | `7b-auto` | warehouse, loading_dock |
| `ind_conveyor_turn_90` | `metric` | `floor` | `1400x1400x820` | — | 1720 | `hero-gemini` | warehouse, loading_dock |
| `ind_conveyor_incline_3m` | `c12` | `floor` | `3000x820x2100` | — | 1460 | `7b-auto` | warehouse, loading_dock |
| `ind_electrical_switchgear` | `metric` | `floor` | `1200x620x2120` | `switch_door_l`, `switch_door_r`, `disconnect_handle` | 2160 | `hero-gemini` | utility_room, warehouse, garage, server_room |
| `ind_wall_breaker_panel` | `metric` | `wall` | `520x180x880` | `panel_door_hinge` | 940 | `7b-auto` | utility_room, warehouse, garage, stockroom, hallway |
| `ind_industrial_boiler` | `metric` | `floor` | `1360x2400x2240` | `valve_wheel_spin` | 2540 | `hero-gemini` | utility_room, warehouse |
| `ind_diesel_generator` | `metric` | `floor` | `1240x2680x1780` | `gen_door_l`, `gen_door_r` | 2740 | `hero-gemini` | utility_room, warehouse, garage, loading_dock |
| `ind_forklift_charging_dock` | `metric` | `floor` | `1480x760x1340` | `charger_service_door` | 1440 | `7b-auto` | warehouse, loading_dock |
| `ind_forklift_electric` | `metric` | `floor` | `1160x2480x2160` | `mast_fork_lift` | 2980 | `hero-gemini` | warehouse, loading_dock |
| `ind_pallet_jack_manual` | `metric` | `floor` | `560x1520x1220` | `tiller_steer` | 1060 | `7b-auto` | warehouse, loading_dock, stockroom, supermarket |
| `ind_loading_dock_bumper` | `metric` | `wall` | `1200x140x520` | — | 520 | `7b-auto` | loading_dock, warehouse |
| `ind_loading_dock_leveler` | `c12` | `floor` | `3000x2400x480` | `dock_ramp_hinge`, `dock_lip_hinge` | 1960 | `hero-gemini` | loading_dock, warehouse |
| `ind_hazmat_chemical_cabinet` | `metric` | `floor` | `1100x480x1660` | `hazmat_door_l`, `hazmat_door_r` | 1460 | `7b-auto` | warehouse, garage, workshop, utility_room |
| `ind_ibc_tote_1000l` | `metric` | `floor` | `1200x1000x1160` | — | 1220 | `7b-auto` | warehouse, loading_dock, utility_room |
| `ind_spill_bund_pallet` | `metric` | `floor` | `1320x1320x320` | — | 760 | `7b-auto` | warehouse, garage, utility_room |
| `ind_rolling_warehouse_ladder` | `metric` | `floor` | `760x1680x2320` | — | 1420 | `7b-auto` | warehouse, stockroom |
| `ind_overhead_gantry_3m` | `c12` | `floor` | `3000x1260x3100` | `hoist_trolley_slide` | 2080 | `hero-gemini` | warehouse, workshop, garage |
| `ind_floor_platform_scale` | `metric` | `floor` | `1560x1240x1280` | — | 820 | `7b-auto` | warehouse, loading_dock, stockroom |
| `ind_security_tool_cage_3m` | `c12` | `floor` | `3000x160x2600` | `cage_gate_hinge` | 1680 | `7b-auto` | warehouse, workshop, stockroom |
| `ind_employee_locker_bank` | `metric` | `floor` | `960x480x1860` | `locker_door_1`, `locker_door_2`, `locker_door_3` | 1580 | `7b-auto` | warehouse, garage, utility_room, breakroom |
| `ind_eyewash_safety_shower` | `metric` | `floor` | `680x680x2320` | — | 940 | `7b-auto` | warehouse, workshop, utility_room, garage |
| `ind_gas_cylinder_cage` | `metric` | `floor` | `1160x880x1840` | `cylinder_cage_door` | 1760 | `7b-auto` | warehouse, loading_dock, garage, workshop |
| `ind_wire_mesh_container` | `metric` | `floor` | `1200x1000x960` | `drop_gate_hinge` | 1240 | `7b-auto` | warehouse, loading_dock, workshop |
| `ind_dust_collector_cyclone` | `metric` | `floor` | `960x960x2580` | — | 1920 | `hero-gemini` | workshop, warehouse, utility_room |
| `ind_exhaust_louver_fan` | `metric` | `wall` | `1200x340x1200` | `fan_blade_spin` | 1160 | `7b-auto` | warehouse, garage, workshop, utility_room |
| `ind_packing_workbench` | `metric` | `floor` | `1820x840x1860` | — | 1340 | `7b-auto` | warehouse, loading_dock, stockroom |
| `ind_control_console_desk` | `metric` | `floor` | `1240x780x1160` | `console_service_door` | 1420 | `7b-auto` | warehouse, utility_room, loading_dock, server_room |
| `ind_pipe_manifold_valves` | `metric` | `wall` | `1440x380x1680` | — | 1280 | `7b-auto` | utility_room, warehouse, garage |
| `ind_highbay_pendant_lamp` | `metric` | `ceiling` | `520x520x580` | — | 580 | `7b-auto` | warehouse, garage, workshop, loading_dock, supermarket |

