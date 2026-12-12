#!/usr/bin/env python3
"""Generate docs/metropolis-work-orders/monster_truck_100.jsonl (schema == mega_wishlist_queue.jsonl).

  python tools/gen_monster_truck_wishlist.py
Then feed it to the local model:  point run_wishlist.py QUEUE at this file (or --queue if added).
Buckets: mt_smash 25 | mt_track 20 | mt_hat 20 | mt_jumbo 20 | mt_rally 15 = 100.
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs" / "metropolis-work-orders" / "monster_truck_100.jsonl"
TAIL = " Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."
SINGLE = " One connected island (islands == 1), every part touching its neighbour."
DEBRIS = " Keep {} as separate islands so they fly apart as debris."
HAT = (" Hollow shell that bolts onto MountSocket_Hat of a grey tube-frame chassis; authored -Y is the front, +X front-left;"
       " open underside so the chassis fits.")
JUMBO = " Chrome look for the 320x240 Jumbotron scene; separate islands allowed."

# (id, category, dims_mm, joints, tri_budget, tier, roles, body, extra)
R = []


def add(i, cat, dims, joints, tri, tier, roles, body, extra=""):
    R.append((i, cat, dims, joints, tri, tier, roles, body, extra))


# ---------------- Bucket 1: smashables (25) ----------------
S, C = "mt_smash", "mt_smash"
add("mt_smash_camper_trailer_rv", C, [6500, 2300, 2800], ["door"], 3000, "hero-gemini", ["stadium"],
    "beige 1970s camper trailer RV: `painted_metal` (#d8cfb0) box body with brown stripe band (#7a4b2a), `fabric` (#d9622b) striped side awning on two `aluminium` poles, `glass` (#8fb8c8) windows, `rubber` (#1a1a1a) 2 wheels, `steel` (#8a8d92) A-frame tow hitch.",
    DEBRIS.format("body, awning, door and wheels"))
add("mt_smash_flatnose_school_bus", C, [9000, 2400, 3000], ["door"], 8000, "hero-gemini", ["stadium"],
    "yellow flat-nose school bus stunt prop: `painted_metal` (#f2b705) box body, black rub-rail stripes (#111111), `glass` (#8fb8c8) window row, `rubber` (#1a1a1a) 4 wheels, `chrome` (#c9ccd1) bumpers, folding `painted_metal` stop arm on the left side.",
    DEBRIS.format("body, bumpers, door and wheels"))
add("mt_smash_porta_potty", C, [1200, 1200, 2300], ["door"], 800, "7b-auto", ["stadium"],
    "blue plastic festival porta-potty booth: `plastic` (#2457c5) body, lighter `plastic` (#4f86e8) hinged door with vent slot, white `plastic` (#f2f2f2) roof cap and vent stack.",
    DEBRIS.format("body, door and roof"))
add("mt_smash_speedboat_on_trailer", C, [7000, 2400, 2200], [], 3000, "hero-gemini", ["stadium"],
    "fiberglass speedboat on rusty two-wheel trailer: `glossy_plastic` (#e8e8ea) hull with blue stripe (#1e4fa3), `leather` (#3a3a40) bench seats, `glass` (#8fb8c8) windshield, `steel` (#7b4a2b) rusty trailer frame, `rubber` (#1a1a1a) 2 wheels.",
    DEBRIS.format("boat and trailer"))
add("mt_smash_above_ground_pool", C, [4800, 4800, 1200], [], 3000, "7b-auto", ["stadium"],
    "above-ground backyard swimming pool with ladder: `steel` (#9aa0a6) round wall ring, `water` (#3fa7d6) disc 100 mm below the rim, `aluminium` (#c9ccd1) A-frame ladder over the rim.",
    DEBRIS.format("pool wall and ladder"))
add("mt_smash_ticket_kiosk", C, [2400, 2400, 2600], ["window_hatch"], 800, "7b-auto", ["stadium"],
    "wooden county-fair ticket kiosk: `pine` (#b98a52) booth walls, `painted_metal` (#c0262d) peaked roof, `glass` (#8fb8c8) ticket window with `oak` (#7a4e2d) counter ledge, `light` (#ffe45e) sign board on the front.",
    DEBRIS.format("roof, walls and sign"))
add("mt_smash_hot_dog_cart", C, [2000, 1200, 2200], ["lid"], 800, "7b-auto", ["stadium"],
    "hot dog concession cart: `steel` (#c9ccd1) steamer box with `chrome` (#d8dade) lid, `painted_metal` (#c0262d) cabinet, `rubber` (#1a1a1a) 2 wheels, red-and-yellow `fabric` (#e0a800) umbrella on a `aluminium` pole.",
    DEBRIS.format("cart, umbrella and wheels"))
add("mt_smash_tin_tool_shed", C, [2400, 1800, 2100], ["door"], 800, "7b-auto", ["stadium"],
    "corrugated tin backyard tool shed: `steel` (#9aa0a6) ribbed walls, sloped `steel` (#7d838a) roof, `painted_metal` (#4a6b3a) double door with `brass` (#b08d3c) handle.",
    DEBRIS.format("walls, roof and door"))
add("mt_smash_pallet_stack", C, [1200, 1000, 1200], [], 800, "7b-auto", ["stadium"],
    "stack of 8 wooden shipping pallets: `pine` (#c9a46a) deck boards on 3 stringers each, slight sideways shift per layer (max 60 mm).",
    DEBRIS.format("each pallet"))
add("mt_smash_oil_drum_pyramid", C, [1800, 600, 2650], [], 800, "7b-auto", ["stadium"],
    "pyramid of 10 red 55-gallon oil drums in rows of 4-3-2-1: `painted_metal` (#b3261e) drums (600 mm dia, 880 mm tall, stacked 4-3-2-1 rows) with `steel` (#6b6f75) rolling-ring ridges.",
    DEBRIS.format("each drum"))
add("mt_smash_jersey_barrier", C, [2000, 600, 1000], [], 800, "7b-auto", ["stadium"],
    "orange water-filled jersey barrier: `plastic` (#f26a1b) tapered hollow body with white `plastic` (#f2f2f2) stripe band and a `plastic` (#c24d0e) fill cap.",
    DEBRIS.format("body and cap"))
add("mt_smash_lattice_billboard_frame", C, [6000, 300, 6000], [], 800, "7b-auto", ["stadium"],
    "white wooden lattice billboard sign frame: `pine` (#f1efe8) rectangular frame with diagonal lattice slats, two `pine` (#d8d4c8) support posts to the ground, `fabric` (#e8e8e8) blank face panel.",
    DEBRIS.format("frame, posts and face panel"))
add("mt_smash_dunk_tank", C, [2400, 2000, 3500], ["paddle"], 3000, "hero-gemini", ["stadium"],
    "carnival dunk tank booth: `glass` (#8fb8c8) front tank wall, `water` (#3fa7d6) fill, `painted_metal` (#c0262d) frame with striped awning, `steel` (#c9ccd1) bullseye target paddle on an arm, `pine` (#b98a52) seat plank above the water.",
    DEBRIS.format("frame, glass, awning and target"))
add("mt_smash_popcorn_cart", C, [1500, 900, 2000], ["door"], 800, "7b-auto", ["stadium"],
    "popcorn machine cart: `glass` (#cfe3ea) kettle cabinet, `painted_metal` (#c0262d) base with `light` (#ffe45e) marquee top, `brass` (#b08d3c) spoked wheels (2).",
    DEBRIS.format("cabinet glass, marquee and wheels"))
add("mt_smash_phone_booth", C, [1000, 1000, 2500], ["door"], 800, "7b-auto", ["stadium"],
    "vintage phone booth: `painted_metal` (#b3261e) frame, `glass` (#8fb8c8) 3x3 grid window panels on four sides, `chrome` (#c9ccd1) phone box inside, `painted_metal` (#8e1b15) roof cap with `light` (#ffe45e) sign.",
    DEBRIS.format("roof, door and glass panels"))
add("mt_smash_giant_burger_statue", C, [2500, 2500, 3500], [], 3000, "7b-auto", ["stadium"],
    "fiberglass roadside giant burger statue: `leather` (#c88a3a) top bun with `sand` (#f1e2b5) sesame bumps, `leaf` (#4caf50) lettuce ruffle, `painted_metal` (#7a3a1a) patty, `plastic` (#f2b705) cheese slice, `leather` (#b57a30) bottom bun on a `steel` (#6b6f75) pole base.",
    DEBRIS.format("each bun, patty, cheese and lettuce layer"))
add("mt_smash_motel_neon_arrow", C, [4000, 300, 6000], [], 800, "7b-auto", ["stadium"],
    "roadside motel neon arrow sign: `steel` (#6b6f75) tall pole, `painted_metal` (#f2f2f2) arrow cabinet pointing down, `light` (#ff3b8d) neon arrow border tube, `light` (#ffe45e) MOTEL letter bar.",
    DEBRIS.format("arrow cabinet and pole"))
add("mt_smash_light_tower_trailer", C, [3500, 1800, 7000], [], 3000, "hero-gemini", ["stadium"],
    "portable diesel light tower trailer: `painted_metal` (#e0a800) generator box on `steel` (#4a4d52) 2-wheel trailer, telescoping `steel` (#9aa0a6) mast, `steel` (#2c3036) lamp bar with 4 `light` (#fff7c2) halide lamps at the top, `rubber` (#1a1a1a) 2 wheels.",
    DEBRIS.format("generator box, mast, lamp bar and wheels"))
add("mt_smash_green_dumpster", C, [1800, 1200, 1400], ["lid_left", "lid_right"], 800, "7b-auto", ["stadium"],
    "green commercial steel dumpster: `painted_metal` (#2f6b3a) tapered box with `steel` (#6b6f75) fork pockets, two flip lids `plastic` (#1c1c1c) with hinges, `steel` (#6b6f75) 4 small wheels.",
    DEBRIS.format("body and both lids"))
add("mt_smash_tractor_tire_stack", C, [1600, 1600, 1600], [], 800, "7b-auto", ["stadium"],
    "stack of 3 tractor tires bound with chains: `rubber` (#1a1a1a) fat treaded tori with `steel` (#8a8d92) 3 chain loops around the stack.",
    DEBRIS.format("each tire"))
add("mt_smash_picnic_table", C, [1800, 1700, 780], [], 800, "7b-auto", ["stadium"],
    "wooden picnic table with attached benches: `pine` (#c9a46a) tabletop slats and two bench planks on `pine` (#a8834f) A-frame leg pairs.",
    DEBRIS.format("tabletop, each bench and leg frame"))
add("mt_smash_bleacher_rack", C, [4800, 3200, 2200], [], 3000, "7b-auto", ["stadium"],
    "mobile bleacher seating rack, four rows: `aluminium` (#c9ccd1) tiered plank rows, `steel` (#6b6f75) side frames with diagonal bracing, `steel` (#4a4d52) rail on top, `rubber` (#1a1a1a) 4 caster wheels.",
    DEBRIS.format("each plank row and side frame"))
add("mt_smash_flamingo_flock", C, [2000, 1500, 1200], [], 800, "7b-auto", ["stadium"],
    "plastic yard flamingo flock of 5 on wire legs: `plastic` (#ff6fa3) curved neck bodies, `plastic` (#f2f2f2) beaks with black tips (#111111), `steel` (#6b6f75) thin wire legs into 5 small bases.",
    DEBRIS.format("each flamingo"))
add("mt_smash_propane_cage", C, [1800, 1200, 1800], ["gate"], 800, "7b-auto", ["stadium"],
    "propane tank cage: `steel` (#6b6f75) wire-mesh cage frame with swing gate, 6 white `painted_metal` (#f2f2f2) 20 lb tanks with `brass` (#b08d3c) valve caps.",
    DEBRIS.format("cage frame, gate and each tank"))
add("mt_smash_cardboard_box_fort", C, [2400, 2000, 2000], [], 800, "7b-auto", ["stadium"],
    "cardboard appliance box fort: 6 stacked `fabric` (#b98a52) fridge, washer and TV boxes of varied sizes, `fabric` (#8a6a3a) taped seams, a flag `fabric` (#c0262d) on a `pine` (#c9a46a) stick.",
    DEBRIS.format("each box"))

# ---------------- Bucket 2: arena ramps / track tiles (20), single island ----------------
T = "mt_track"
add("mt_track_container_backflip_wall", T, [6058, 2438, 6058], [], 4000, "hero-gemini", ["stadium"],
    "corrugated shipping container stood vertical as a backflip wall: `painted_metal` (#b3261e) ribbed walls, `steel` (#6b6f75) corner castings and locking bars, `concrete` (#8f8d88) base wedge anchoring one long edge.", SINGLE)
add("mt_track_container_kicker_double", T, [6000, 6000, 5200], [], 4000, "hero-gemini", ["stadium"],
    "double stacked shipping container kicker ramp: two `painted_metal` (#1e4fa3) and (#e0a800) containers stacked, `steel` (#9aa0a6) sloped ramp deck along the front, `concrete` (#8f8d88) side blocks.", SINGLE)
add("mt_track_truss_crossover_ramp", T, [6000, 6000, 2000], [], 4000, "hero-gemini", ["stadium"],
    "steel truss crossover bridge ramp: `steel` (#9aa0a6) triangulated truss sides, `steel` (#6b6f75) grate deck rising 2000 mm, `painted_metal` (#e0a800) rails.", SINGLE)
add("mt_track_dirt_tabletop_timber", T, [6000, 6000, 1500], [], 4000, "7b-auto", ["stadium"],
    "dirt tabletop jump mound with timber retaining wall: `soil` (#6b4a2f) trapezoid mound, flat top, `pine` (#a8834f) horizontal log retaining wall on the sides.", SINGLE)
add("mt_track_quarter_pipe_berm", T, [6000, 6000, 3000], [], 4000, "7b-auto", ["stadium"],
    "steep quarter-pipe dirt berm corner: `soil` (#6b4a2f) curved 12-gon quarter-pipe wall rising 3000 mm, `pine` (#a8834f) edge boards.", SINGLE)
add("mt_track_car_crush_wedge", T, [3000, 3000, 1000], [], 1500, "7b-auto", ["stadium"],
    "steel grate car-crush approach wedge ramp rising from z=0 to 1000 mm: `steel` (#9aa0a6) grate surface, `painted_metal` (#e8c21a) side rails.", SINGLE)
add("mt_track_stadium_wall_fence", T, [6000, 500, 3000], [], 1500, "7b-auto", ["stadium"],
    "concrete stadium wall segment with catch fence: `concrete` (#8f8d88) wall 1400 mm tall with sponsor band `painted_metal` (#c0262d) along the base, `steel` (#9aa0a6) posts and red-and-white `fabric` (#e8e8e8) catch fence on top.", SINGLE)
add("mt_track_tire_archway_tunnel", T, [8000, 4000, 6000], [], 4000, "hero-gemini", ["stadium"],
    "giant monster tire archway entrance tunnel: `rubber` (#1a1a1a) 12 half-buried huge tires forming an arch, `steel` (#9aa0a6) rim hubs, `painted_metal` (#c0262d) sponsor banner across the top.", SINGLE)
add("mt_track_start_light_gantry", T, [6000, 1000, 3500], [], 1500, "7b-auto", ["stadium"],
    "dual-lane Christmas-tree drag starting light gantry: `steel` (#6b6f75) two legs and top beam, two vertical light trees with `light` (#ff3030), (#ffe45e), (#30ff60) lamps.", SINGLE)
add("mt_track_finish_line_arch", T, [6000, 1000, 5000], [], 4000, "7b-auto", ["stadium"],
    "checkered finish line truss arch with banners: `aluminium` (#c9ccd1) box-truss arch, `fabric` (#f2f2f2) and (#111111) checkered banners hanging, `steel` (#6b6f75) base plates.", SINGLE)
add("mt_track_mud_pit_log_border", T, [6000, 6000, 600], [], 1500, "7b-auto", ["stadium"],
    "mud pit trough with log retaining walls: `soil` (#4a3322) recessed pit floor, `bark` (#6b4a2f) log walls on all four sides.", SINGLE)
add("mt_track_seesaw_balance_bridge", T, [6000, 3000, 1200], [], 4000, "7b-auto", ["stadium"],
    "seesaw teeter-totter steel balance bridge (static): `steel` (#9aa0a6) tilted deck plank, `painted_metal` (#e8c21a) fulcrum frame, `steel` (#6b6f75) guide rails.", SINGLE)
add("mt_track_log_crawl_frame", T, [6000, 3000, 1500], [], 4000, "7b-auto", ["stadium"],
    "log crawl obstacle pile bolted in a frame: `bark` (#6b4a2f) piled logs, `steel` (#6b6f75) bolted outer frame with `painted_metal` (#e8c21a) corner posts.", SINGLE)
add("mt_track_culvert_pyramid", T, [6000, 3000, 2000], [], 4000, "7b-auto", ["stadium"],
    "concrete culvert pipe pyramid crawl obstacle: `concrete` (#8f8d88) 6 stacked pipe cylinders in 3-2-1 rows, `steel` (#6b6f75) retaining end plates.", SINGLE)
add("mt_track_flame_projector_pod", T, [1200, 1200, 1000], [], 1500, "7b-auto", ["stadium"],
    "stadium pyrotechnic flame projector box pod: `steel` (#4a4d52) box, `steel` (#9aa0a6) angled nozzle, `painted_metal` (#e0a800) hazard stripe band.", SINGLE)
add("mt_track_jumbotron_rig", T, [4000, 4000, 4000], [], 4000, "hero-gemini", ["stadium"],
    "four-way jumbotron ceiling scoreboard rig: `steel` (#6b6f75) center truss cube, four `light` (#1e1e26) screen faces, `steel` (#9aa0a6) four hanging cables up.", SINGLE)
add("mt_track_floodlight_tower", T, [3000, 3000, 15000], [], 4000, "hero-gemini", ["stadium"],
    "stadium halide floodlight tower truss: `steel` (#9aa0a6) 15 m lattice mast with 3 cross braces, `steel` (#4a4d52) lamp bank frame of 12 `light` (#fff7c2) lamps at the top.", SINGLE)
add("mt_track_staging_pad_bollards", T, [6000, 6000, 300], [], 1500, "7b-auto", ["stadium"],
    "staging box painted concrete pad with bollard posts: `concrete` (#8f8d88) slab with painted `painted_metal` (#e8c21a) box lines, 4 `steel` (#6b6f75) bollards at the corners.", SINGLE)
add("mt_track_inflatable_arch_gate", T, [8000, 3000, 6000], [], 4000, "7b-auto", ["stadium"],
    "sponsor inflatable arch gate, angular low-poly: `fabric` (#e03a3a) angular blocky arch with `fabric` (#f2f2f2) lettering band and `fabric` (#1e4fa3) base legs.", SINGLE)
add("mt_track_judge_podium_desk", T, [6000, 1000, 1200], [], 1500, "7b-auto", ["stadium"],
    "judge scoring podium desk with three digital panels: `walnut` (#5c3a21) long desk, `steel` (#6b6f75) legs, 3 `light` (#30ff60) score panels on `steel` (#2c3036) stands.", SINGLE)

# ---------------- Bucket 3: hats (20), single island, body shells ----------------
H = "mt_hat"
# Hat envelope == reference hat monster_truck_skins_512.glb (MonsterTruckShell): 0.4834 W x 1.000 L x 0.3346 H m, 472 tris,
# base at y=0. Length runs along authored Y (-Y = front).
# Scaled 4.2x (bpy) -> sand3d/fixtures/monster_truck/hat_*_4200.glb: 2030 W x 4200 L x 1405 H mm.
HD = [2030, 4200, 1405]
hats = [
    ("mt_hat_1950_panel_van", "1950 Chevy panel van body shell: `painted_metal` (#2f6b8a) rounded fenders, `chrome` (#c9ccd1) split grille bar, round `light` (#fff7c2) headlights, `glass` (#8fb8c8) windshield."),
    ("mt_hat_goblin_head_cowl", "snarling goblin head cowl shell: `leaf` (#4caf50) angular face with pointed ears, `painted_metal` (#f2f2f2) fangs, `light` (#ffe45e) eye slits."),
    ("mt_hat_great_white_shark", "great white shark fuselage shell: `painted_metal` (#8a9aa8) torpedo body, `painted_metal` (#f2f2f2) belly, open `painted_metal` (#b3261e) jaws with `plastic` (#f2f2f2) teeth, dorsal fin."),
    ("mt_hat_bull_skull_horned", "horned bull skull hood and cab shell: `ceramic` (#e8e0cc) skull with big curved horns, dark `painted_metal` (#2c3036) eye sockets."),
    ("mt_hat_triceratops_armored", "armored triceratops dino head shell: `leaf` (#6a8f3a) head with bony frill and three horns `ceramic` (#e8e0cc)."),
    ("mt_hat_1959_cadillac_tailfin", "chrome 1959 Cadillac Eldorado shell: `chrome` (#d8dade) body, tall rear tailfins with `light` (#ff3030) bullet taillights."),
    ("mt_hat_ice_cream_van_roof_cone", "retro ice cream van shell: `painted_metal` (#f2f2f2) body with `painted_metal` (#ff6fa3) stripe, a giant `foam` (#f1e2b5) cone and `painted_metal` (#ff6fa3) scoop on the roof."),
    ("mt_hat_iron_knight_helmet", "medieval iron knight helmet shell: `steel` (#8a8d92) helm with visor slit, `steel` (#c9ccd1) crest ridge, `brass` (#b08d3c) rivets."),
    ("mt_hat_woodgrain_station_wagon", "1970s woodgrain station wagon shell: `painted_metal` (#c9a46a) body, `walnut` (#5c3a21) side woodgrain panels, `steel` (#c9ccd1) roof rack."),
    ("mt_hat_giant_high_top_sneaker", "giant high-top sneaker shell: `fabric` (#e03a3a) upper, `plastic` (#f2f2f2) toe cap and sole, `fabric` (#f2f2f2) laces."),
    ("mt_hat_ufo_saucer_dome", "UFO flying saucer shell: `chrome` (#c9ccd1) disc hull, `glass` (#8fb8c8) bubble dome, `light` (#30ff60) rim lights."),
    ("mt_hat_dump_truck_tilted_bed", "dump truck cab and tilted ribbed bed shell: `painted_metal` (#e0a800) cab, ribbed `steel` (#6b6f75) bed tilted 25 degrees."),
    ("mt_hat_1930s_hot_rod_coupe", "1930s hot rod coupe, chopped roof: `painted_metal` (#b3261e) flame-painted body, `chrome` (#c9ccd1) exposed grille, flat black roof (#111111)."),
    ("mt_hat_cyberpunk_wedge", "cyberpunk wedge supercar shell: `painted_metal` (#2c3036) sharp angular body, `light` (#30e0ff) neon strip along the sides."),
    ("mt_hat_pirate_galleon_hull", "pirate galleon wooden hull shell: `oak` (#7a4e2d) plank hull, `brass` (#b08d3c) cannon ports, `fabric` (#e8e8e8) furled sail."),
    ("mt_hat_giant_shopping_cart", "giant shopping cart wire-frame hat: `chrome` (#c9ccd1) wire grid basket, `plastic` (#e03a3a) child seat flap."),
    ("mt_hat_vintage_fire_engine_bell", "vintage fire engine cab shell: `painted_metal` (#b3261e) cab, `brass` (#b08d3c) bell on top, `chrome` (#c9ccd1) ladder rails."),
    ("mt_hat_excavator_cab", "articulated excavator cab shell: `painted_metal` (#f2b705) cab, `glass` (#8fb8c8) big windows, `steel` (#4a4d52) short boom arm."),
    ("mt_hat_giant_toilet_bowl", "giant toilet bowl throne shell: `ceramic` (#f2f2f2) bowl and tank, `plastic` (#c9a46a) seat lid, `chrome` (#c9ccd1) flush handle."),
    ("mt_hat_dragon_scaled_winged", "roaring dragon scaled winged shell: `leaf` (#6a2a8a) scaled head and back, `leaf` (#4a1a6a) wing membranes, `ceramic` (#e8e0cc) horns."),
]
for i, d in hats:
    add(i, H, HD, [], 1200, "7b-auto", ["stadium", "hat"], d, SINGLE + HAT)

# ---------------- Bucket 4: jumbotron bowling-screen props (20) ----------------
J = "mt_jumbo"
jumbo = [
    ("mt_jumbo_pin_with_sunglasses", [800, 800, 1800], "anthropomorphic bowling pin with wraparound sunglasses: `glossy_plastic` (#f2f2f2) pin body with `painted_metal` (#c0262d) neck stripes, `chrome` (#111111) shades."),
    ("mt_jumbo_ball_angry_eyebrows", [1000, 1000, 1000], "glossy bowling ball with angry eyebrows: `glossy_plastic` (#1e4fa3) sphere, `chrome` (#111111) slanted eyebrow bars, finger holes."),
    ("mt_jumbo_chrome_tweezers_claw", [800, 800, 2200], "giant chrome tweezers claw from the sky: `chrome` (#c9ccd1) two long pinch arms, hinge top."),
    ("mt_jumbo_thermometer_bulging_bulb", [600, 600, 2000], "glass thermometer tube with bulging red bulb: `glass` (#cfe3ea) tube, `light` (#ff3030) mercury column and bulb."),
    ("mt_jumbo_sun_face_aviators", [1400, 400, 1400], "cartoon sun face with aviator shades: `light` (#ffd23a) disc with 12 triangle rays, `chrome` (#111111) aviators."),
    ("mt_jumbo_trophy_flexing_arms", [1000, 700, 1800], "golden trophy cup with flexing biceps: `brass` (#d4a843) cup, `brass` (#b08d3c) two bent arm tubes with fists, `marble` (#f2f2f2) base."),
    ("mt_jumbo_surfboard_flames", [800, 400, 2000], "checkerboard surfboard with twin exhaust flames: `chrome` (#f2f2f2) and (#111111) checker board, two `chrome` (#c9ccd1) exhaust pipes with `light` (#ff7a1a) flames."),
    ("mt_jumbo_volcano_island", [1800, 1800, 1400], "low-poly erupting volcano island with lava plume: `rock` (#6b4a2f) cone, `light` (#ff5a1a) lava streams and plume, `sand` (#f1e2b5) island base."),
    ("mt_jumbo_exclamation_bolt", [600, 300, 1600], "beveled exclamation mark bolt symbol: `chrome` (#ffd23a) zigzag bolt bar plus a dot below."),
    ("mt_jumbo_foam_finger_number_one", [600, 400, 1800], "giant foam finger number one: `foam` (#ff6a1a) pointing glove with `foam` (#f2f2f2) cuff."),
    ("mt_jumbo_soda_can_crushed_splash", [800, 800, 1400], "green citrus soda can crushed mid-splash: `aluminium` (#4caf50) dented can, `water` (#7de07a) splash crown on top."),
    ("mt_jumbo_dynamite_bundle", [900, 500, 1000], "dynamite bundle with oversized sparking fuse: `painted_metal` (#c0262d) 6 sticks bound by `fabric` (#c9a46a) tape, `fabric` (#8a6a3a) fuse, `light` (#ffe45e) spark star."),
    ("mt_jumbo_chrome_skeleton_hand_horns", [700, 400, 1500], "chrome skeleton hand throwing rock horns: `chrome` (#c9ccd1) finger bones, rock-and-roll horns gesture."),
    ("mt_jumbo_floating_broken_column", [800, 800, 2000], "floating roman marble pedestal column, broken: `marble` (#f2f2f2) shaft with jagged top, separate `marble` (#e0e0e0) fallen chunk."),
    ("mt_jumbo_anvil_100_ton", [1200, 600, 800], "cartoon anvil 100 ton trapezoid weight: `steel` (#2c3036) body, `chrome` (#c9ccd1) horn, white `painted_metal` (#f2f2f2) label '100T' band."),
    ("mt_jumbo_wireframe_saturn", [1600, 1600, 1000], "neon wireframe Saturn planet with rings: `light` (#30e0ff) planet latitude lines, `light` (#ff3b8d) two tilted ring tori."),
    ("mt_jumbo_star_medal_checkered_ribbons", [800, 200, 1400], "spinning gold star medal with checkered ribbons: `brass` (#d4a843) five-point star disc, `fabric` (#f2f2f2) and (#111111) checkered ribbon pair."),
    ("mt_jumbo_chattering_dentures_windup", [900, 500, 800], "giant dentures chattering teeth wind-up toy: `ceramic` (#f2f2f2) upper and lower tooth rows, `plastic` (#ff6fa3) gums, `steel` (#c9ccd1) wind-up key and two feet."),
    ("mt_jumbo_crt_exploding_screen", [1200, 1000, 1200], "retro CRT television with exploding screen frame: `plastic` (#2c3036) bulky case, `glass` (#8fb8c8) cracked screen shards bursting outward."),
    ("mt_jumbo_disco_ball_headers", [1200, 1200, 1400], "disco mirror ball with exhaust headers: `chrome` (#c9ccd1) faceted sphere, 4 `chrome` (#d8dade) curved exhaust header pipes."),
]
for i, d, b in jumbo:
    add(i, J, d, [], 1200, "7b-auto", ["jumbotron"], b, JUMBO)

# ---------------- Bucket 5: rural rally clutter (15) ----------------
Y = "mt_rally"
add("mt_rally_covered_creek_bridge", Y, [6000, 6000, 4000], [], 8000, "hero-gemini", ["rally"],
    "wooden covered creek bridge: `oak` (#7a4e2d) deck and walls, `pine` (#a8834f) pitched roof, breakable `pine` (#c9a46a) railings along the sides.",
    DEBRIS.format("each railing section"))
add("mt_rally_grain_silo", Y, [6000, 6000, 18000], [], 3000, "7b-auto", ["rally"],
    "rusty grain silo tower: `steel` (#8a5a3a) corrugated cylinder, conical `steel` (#7d838a) tin roof, `steel` (#6b6f75) ladder cage up the side.", SINGLE)
add("mt_rally_timber_barn_hayloft", Y, [12000, 10000, 9000], [], 8000, "hero-gemini", ["rally"],
    "red timber barn with open hayloft jump-through: `painted_metal` (#b3261e) plank walls, white trim, `steel` (#7d838a) gambrel roof, open hayloft door through the gable.", SINGLE)
add("mt_rally_quarry_conveyor_hopper", Y, [8000, 4000, 8000], [], 8000, "hero-gemini", ["rally"],
    "quarry conveyor belt hopper ramp structure: `steel` (#e0a800) inclined conveyor frame, `rubber` (#1a1a1a) belt, `steel` (#6b6f75) hopper funnel, support legs.", SINGLE)
add("mt_rally_saguaro_cactus_cluster", Y, [3000, 3000, 4000], [], 800, "7b-auto", ["rally"],
    "destructible desert saguaro cactus cluster of 3: `leaf` (#4a8a3a) trunks with two raised arms each, `sand` (#d8b878) small base mounds.",
    DEBRIS.format("each cactus"))
add("mt_rally_bayou_dock_pier", Y, [3000, 9000, 800], [], 800, "7b-auto", ["rally"],
    "bayou wooden boat dock pier on pilings: `pine` (#a8834f) plank deck, `bark` (#6b4a2f) 6 piling posts below.", SINGLE)
add("mt_rally_lumber_log_pile", Y, [6000, 3000, 2500], [], 800, "7b-auto", ["rally"],
    "stacked lumber mill timber log pile: `bark` (#6b4a2f) 15 logs in 5-4-3-2-1 pyramid.",
    DEBRIS.format("each log"))
add("mt_rally_minecart_trestle_arch", Y, [6000, 4000, 4000], [], 3000, "7b-auto", ["rally"],
    "abandoned minecart trestle wooden arch: `oak` (#7a4e2d) A-frame arch bents, `steel` (#8a5a3a) rusty rails on top, `steel` (#6b6f75) rusty minecart on the track.", SINGLE)
add("mt_rally_windmill_water_pump", Y, [4000, 4000, 12000], [], 3000, "7b-auto", ["rally"],
    "windmill water pump lattice tower: `steel` (#9aa0a6) 4-leg lattice tower, `steel` (#c9ccd1) bladed wheel on top, `steel` (#6b6f75) tail vane, small tank at the base.", SINGLE)
add("mt_rally_hay_bale_round", Y, [1600, 1600, 1600], [], 800, "7b-auto", ["rally"],
    "round hay bale roll obstacle: `sand` (#d8b86a) cylinder 1600 mm with `fabric` (#c9a46a) twine bands.", SINGLE)
add("mt_rally_sawhorse_barricade", Y, [2000, 1200, 1000], [], 800, "7b-auto", ["rally"],
    "road construction sawhorse barricade with flasher: `plastic` (#f26a1b) striped rail boards, `plastic` (#f2f2f2) stripes, `light` (#ffe45e) flasher lamp on top.",
    DEBRIS.format("rail board and lamp"))
add("mt_rally_chevron_turn_sign_row", Y, [6000, 300, 2000], [], 800, "7b-auto", ["rally"],
    "chevron sharp-turn yellow highway sign row: 5 `painted_metal` (#f2b705) signs with black chevrons (#111111) on `steel` (#6b6f75) posts.",
    DEBRIS.format("each sign"))
add("mt_rally_gas_station_canopy", Y, [12000, 8000, 5000], [], 8000, "hero-gemini", ["rally"],
    "vintage gas station canopy with two pumps: `painted_metal` (#f2f2f2) flat canopy roof with red band (#c0262d), 4 `steel` (#6b6f75) support columns, two `painted_metal` (#c0262d) pumps with `glass` (#cfe3ea) display.", SINGLE)
add("mt_rally_electromagnet_crane", Y, [6000, 6000, 12000], [], 8000, "hero-gemini", ["rally"],
    "junkyard electromagnet crane boom tower: `painted_metal` (#e0a800) lattice tower, angled `painted_metal` (#e0a800) boom, `steel` (#4a4d52) cable, `steel` (#2c3036) round magnet disc.", SINGLE)
add("mt_rally_roadside_dinosaur_statue", Y, [8000, 3000, 6000], [], 3000, "7b-auto", ["rally"],
    "giant roadside dinosaur tourist trap statue: `plastic` (#4caf50) long-neck brontosaurus body, 4 thick legs, `plastic` (#f2b705) painted belly and eyes.", SINGLE)

assert len(R) == 100, len(R)
ids = [r[0] for r in R]
assert len(set(ids)) == 100

with OUT.open("w", encoding="utf-8") as f:
    for i, cat, dims, joints, tri, tier, roles, body, extra in R:
        x, y, z = dims
        prompt = f"Metric {x}x{y}x{z} mm {body.split(':')[0]} seated at z=0:{body.split(':', 1)[1]}{extra}{TAIL}"
        f.write(json.dumps({
            "id": i, "category": cat, "placement_class": "metric", "room_roles": roles,
            "mount_surface": "floor", "dims_mm": dims, "joints": joints, "tri_budget": tri,
            "tier": tier, "prompt": prompt}, ensure_ascii=False) + "\n")
print(f"wrote {len(R)} rows -> {OUT}")
