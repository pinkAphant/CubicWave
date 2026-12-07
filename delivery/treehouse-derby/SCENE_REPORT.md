# SCENE_REPORT.md — C12 Treefort Clubhouse, North Woods & Downhill Soapbox Derby Course (`c12_scene_treehouse_derby.glb`)

**Date:** 2026-11-23 · **Source:** `sand3d/programs/c12_scene_treehouse_derby.py` · **Builder:** `sand3d/build_treehouse_derby_scene.py` · **Output:** `out_sand3d/c12_scene_treehouse_derby.glb` (`4,834,188` bytes)

## Overview

A walkable and driveable $3.0\text{ m}$ **C12 Treefort Clubhouse, Whimsical North Woods Umbrella Forest, and Ultimate Pine Derby Course** (15-Minute Town Loot + Downhill Smash Race) assembled on the exact $\mathbb{Z}[1/2, \sqrt{3}]$ C12 lattice with `trimesh` concave physics colliders and 33 live articulated `KHR_physics_rigid_bodies` joints:

- **Exact-Math C12 Downhill Street Racetrack ($4.5\text{ m} \to 0.0\text{ m}$ Elevation):**
  - `derby_start_ramp_3x6.glb` ($3.0\times 6.0\times 1.5\text{ m}$, elevated launch ramp with live `gate_drop` starting bar)
  - `R_HillCrest_6x6.glb` ($6.0\times 6.0\times 1.6\text{ m}$ smooth parabolic crest transition from flat staging deck into a $25\%$ grade)
  - `R_HillSlope_6x6.glb` + `S_HillSlope_3x6.glb` (exact $1500\text{ mm}$ half-storey drop per $6000\text{ mm}$ run, $\theta = \arctan(1/4) \approx 14.036^\circ$, flanked by curbed hill sidewalks)
  - `R_HillToe_6x6.glb` (smooth lower run-out curve into horizontal flat asphalt `R_Straight_6x6` and `R_Crosswalk_6x6`)
  - `derby_finish_arch_6x6.glb` ($6.0\times 1.2\times 4.2\text{ m}$ checkered finish gantry with swinging `banner_flap` where **any detached car part, wheel, gadget, or driver crossing the plane wins the race!**)
  - `derby_winners_podium_3x3.glb` ($3.0\times 1.5\times 1.2\text{ m}$ 1st/2nd/3rd tiered championship dance podium with gold/silver/bronze trim, spinning gold pinewood trophy cup `trophy_spin`, and `dance_01..dance_06` victory slot metadata)
- **3 Backyard Derby `@khr3/launchers` Weapons (`c12_launchers`):**
  1. `launcher_potato_cannon.glb` (`3.8 kg`, Schedule-40 white PVC pneumatic spud gun with purple primer joints, pressure gauge, BBQ piezo clicker, and prismatic `pump_slide`)
  2. `launcher_paintball_marker.glb` (`2.4 kg`, woodsball semi-auto paintball marker with top gravity hopper, bottom angled CO2 tank, and reciprocating `bolt_slide`)
  3. `launcher_water_balloon_slingshot.glb` (`1.6 kg`, heavy Y-frame backyard water balloon launcher with surgical tubing bands and prismatic `pouch_pull` loaded with a cyan water balloon)
- **6 Whacky Dreamcast/PS2 Downhill Street Crash Obstacles (`c12_obstacles`):**
  1. `obs_banana_crate_spill.glb` (`24 kg`, toppled wooden produce crate spilling giant curved yellow banana clusters across the asphalt)
  2. `obs_fire_hydrant_geyser.glb` (`68 kg`, sheared red cast-iron municipal fire hydrant with spinning brass pentagon valve `cap_spin` and `"vfxEmitter": "water_geyser"`)
  3. `obs_lemonade_stand_destructible.glb` (`42 kg`, neighborhood kid's plank lemonade stand with pitcher, cups, and swinging `"ICE COLD 25c"` overhead sign `sign_swing`)
  4. `obs_shopping_cart_rogue.glb` (`26 kg`, runaway chrome supermarket shopping cart with 4 caster wheels, red handle bar, and hinged rear basket gate `gate_flap`)
  5. `obs_manhole_pop_hazard.glb` (`45 kg`, open street sewer manhole rim with orange traffic cones, steam vent, and popping cast-iron manhole cover `lid_pop`)
  6. `obs_roadwork_sawhorse_barricade.glb` (`28 kg`, orange-and-white reflective striped A-frame roadwork sawhorse barricade with wet tar patch, concrete block, and spinning amber strobe `beacon_flash`)
- **Elevated C12 Treehouse & *Sandlot* / *Little Rascals* Clubhouse Complex:**
  - Twin old-growth `tree_trunk_pillar_3x3.glb` ($3\times 3\times 3\text{ m}$ 12-gon trunks with flared root buttresses, climbing cleats, and top timber knee-braces) supporting `found_treehouse_deck_3x3.glb` platforms at $z = 3.0\text{ m}$, connected across the canopy by a walkable **`bridge_rope_plank_3x3.glb`** suspension bridge!
  - Reclaimed-lumber clubhouse walls: `wall_clubhouse_plank_3x3.glb`, `wall_clubhouse_door_3x3.glb` ($900\times 2100\text{ mm}$ walkthrough + hinged Z-braced door with peephole slot, `leaf_hinge`), and `wall_clubhouse_shutter_3x3.glb` (prop-open awning lookout shutter, `shutter_flap`), crowned by `tree_canopy_umbrella_cap_3x3.glb` hollow-underside parasol leaf domes, climbed via `ladder_rope_3m.glb`, and furnished with `prop_tree_stump_table.glb` (`65 kg`).
  - Surrounded by 4-tier hollow-underside PSX/Dreamcast Umbrella-Trick pines (`tree_pine_umbrella_3x3.glb`) and a felled $3.0\text{ m}$ **"Every Log Is A Car"** timber chassis (`prop_log_chassis_3m.glb`, `180 kg`).
- **9 Doorless Hop-In Adult IRL-Size Pine Derby Racer Variations (`c12_derby`):**
  1. `veh_derby_racer_1p.glb` (`85 kg`, *Little Rascals* "The Blur" 1-person washboard-nose racer with stovepipe stack & `steer_spin`)
  2. `veh_derby_racer_2p.glb` (`125 kg`, 2-person tandem co-op smash racer with galvanized tub nose, twin headlamps, dual stovepipe stack, `steer_spin` & rear co-driver `brake_lever`)
  3. `veh_derby_bathtub_1p.glb` (`92 kg`, "The Suds Scrambler" cast-iron clawfoot bathtub racer with brass shower-pipe rollbar & valve steering wheel `steer_spin`)
  4. `veh_derby_crate_rod_1p.glb` (`98 kg`, "The Orange Crate Special" half-barrel hot-rod nose + slatted shipping crate cockpit + tall wooden wing & `steer_spin`)
  5. `veh_derby_firetruck_2p.glb` (`138 kg`, "Hook & Ladder #9" 2-person co-op fire-engine derby wagon with side ladders, hose reel, `steer_spin` & swinging brass fire bell `bell_clapper`)
  6. `veh_derby_radio_wagon_1p.glb` (`64 kg`, "The Red Flyer" compact stamped-steel crimson toy wagon with white rolled rim, milk-crate seat, rear pennant mast & T-bar tiller `steer_spin`)
  7. `veh_derby_cardboard_rocket_1p.glb` (`74 kg`, "Appliance Box Apollo" corrugated refrigerator box rocket with stepped red nose cone, silver duct-tape straps, dorsal fin, foil trash-can thruster & flight yoke `steer_spin`)
  8. `veh_derby_viking_keg_1p.glb` (`165 kg`, "The Valhalla Cask" wide heavyweight Colin Khorn Special coopered oak beer barrel brawler with dragon prow, iron hoops, twin Viking round-shields, horn stacks & ship's helm `steer_spin`)
  9. `veh_derby_shopping_trolley_2p.glb` (`118 kg`, "The Checkout Blitz" 2-person loot-hauler wagon with chrome supermarket trolley cage, twin blue ice-chest cooler seats, checkout lane #12 lightbox pole, `steer_spin` & hinged rear `tailgate_drop`)
- **7 Click-Clack Impact-Breakaway Derby Gadgets (`c12_gadgets`, `socketType: "gadget_mount"` + `breakImpulseNs`):**
  - `gadget_pinwheel_spinner.glb` (`pinwheel_spin`), `gadget_kite_ribbon_tail.glb` (`kite_sway`), `gadget_exhaust_bubbles.glb` (`"vfxEmitter": "bubbles"`), `gadget_exhaust_smokestack.glb` (`flapper_cap`, `"vfxEmitter": "black_smoke"`), `gadget_lightbar_siren.glb` (`beacon_spin`), `gadget_party_disco_neon.glb` (`disco_spin`), and `gadget_wheel_spike_hub.glb`.

## Verification (`sand3d/build_treehouse_derby_scene.py`)

- **Nodes / Colliders**: `364` nodes, `364` colliders
- **Physics Joints / Animations**: `33` live `KHR_physics_rigid_bodies` joints (`66` STEP open/close animations)
- **Triangles**: `42,618` triangles (`4,834,188` bytes)
- **World Extents**: `x [-9.12, 15.12] m`, `y_gl [0.00, 9.00] m` (floor `Y = 0.000 m`), `z_gl [-21.00, 15.00] m`
- **Khronos `glTF-Validator`**: **`VALID`** (`0` errors)
