#!/usr/bin/env python3
"""Build tools/night_factory_manifest.json — large interleaved Kolmogorov work order.

Every 5-job cycle produces:
  1. person          (people LoRA — A-pose, T-pose, or natural candid street pose)
  2. crowd           (people LoRA — sidewalks, crosswalks, skateparks, markets, clubs, transit)
  3. vehicle         (cars LoRA   — 45+ distinct PS2/Dreamcast++ car/truck/bus/zamboni/crane/skateboard archetypes)
  4. street_birdseye (world LoRA  — bird's-eye / isometric pixel-snap streets & traffic jams)
  5. place_building  (world LoRA  — burger joint, pot shop, laptop/watch/jewel/book stores, deli, bodega, bar, club, gas, power plant, apt, hotel, school, rural, etc. with REAL openable recessed doorways — NO fake doors)

Wave 1 runs all cycles in `normal` Kolmogorov LoRA mode.
Wave 2 runs the full roster AGAIN in `extra_dither_grungy` PS2 Gouraud + RGB555 extra-dither mode.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "tools" / "night_factory_manifest.json"

STYLE_NORMAL = (
    "Low-poly real-time 3D game screenshot with blunt faceted Dreamcast++ and PS2 geometry, "
    "dense chunky point-sampled pixel textures on every surface, hard aliased edges and clear light."
)

STYLE_GRUNGY = (
    "Medium-low-poly PS2 and Dreamcast++ real-time 3D game screenshot, Gouraud-shaded faceted polygon lighting, "
    "grungy weathered dirty chunky point-sampled pixel textures, heavy grime and oil stains, crunchy aliased edges, "
    "pixelated 15-bit RGB555 hardware color depth with heavy ordered Bayer dithering."
)

NO_FAKE_DOORS_CLAUSE = (
    "real recessed openable entrance doorway with visible interior floor and depth inside, zero flat painted fake doors"
)

PEOPLE: list[tuple[str, str]] = [
    ("ppl_mechanic_apose", "A garage mechanic woman in grease-stained blue coveralls with forehead goggles and leather tool belt standing in a clean rigging A-pose with straight arms held 45 degrees away from sides and open hands, full body head to toe on worn workshop concrete"),
    ("ppl_skater_tpose", "A late-90s street skater in wide baggy denim jeans, faded ringer tee, backwards cap, and scuffed chunky skate shoes in a clean symmetrical T-pose with straight horizontal arms, full body head to toe on asphalt"),
    ("ppl_bodega_clerk_natural", "A tired late-night corner bodega clerk in an open plaid flannel shirt over a stained white tank top holding a pricing gun beside snack racks, natural standing pose, full body"),
    ("ppl_bouncer_apose", "A stocky nightclub bouncer in a black bomber jacket, dark slacks, and heavy boots standing in a clean rigging A-pose with straight arms held 45 degrees out from torso and open palms, full body head to toe on wet pavement"),
    ("ppl_burger_cook_tpose", "A burly fast-food grill cook in a grease-spotted striped apron, paper garrison cap, and checkered kitchen pants in a symmetrical T-pose with horizontal arms, full body head to toe"),
    ("ppl_courier_natural", "A bike messenger in a weathered yellow-and-black utility shell jacket with crossbody courier bag checking a rugged pager on a street corner, natural candid full-body shot"),
    ("ppl_jeweler_natural", "An older watchmaker in a green visor loupe, rolled dress sleeves, and vest leaning over a glass watch counter, natural candid three-quarter view"),
    ("ppl_paramedic_apose", "A city ambulance paramedic in navy reflective-striped EMS trousers and utility vest standing in a clean rigging A-pose with straight arms 45 degrees out from sides, full body head to toe"),
    ("ppl_firefighter_tpose", "A municipal firefighter in sooty tan turnout coat, reflective yellow stripes, and helmet in a symmetrical T-pose with horizontal arms, full body head to toe"),
    ("ppl_dispensary_budtender_natural", "A laid-back pot shop clerk in a tie-dye hoodie, corduroy pants, and lanyard standing beside glass counter jars, natural candid full-body pose"),
    ("ppl_laptop_tech_natural", "A 2000s computer store repair tech in an oversized beige polo shirt, glasses, and wrist grounding strap holding a thick black laptop, natural full-body pose"),
    ("ppl_bookstore_owner_natural", "A disheveled used-bookstore owner in a worn tweed cardigan carrying a tall stack of paperbacks beside wooden shelves, natural candid full-body pose"),
    ("ppl_construction_flagger_apose", "A road-crew worker in a dirty high-vis orange vest, hard hat, dusty jeans, and steel-toe boots in a clean rigging A-pose with straight arms 45 degrees away from torso, full body head to toe"),
    ("ppl_punk_bassist_tpose", "A street punk woman with spiked dyed hair, patched leather vest, plaid trousers, and combat boots in a symmetrical T-pose with horizontal arms, full body head to toe"),
    ("ppl_grandma_groceries_natural", "An elderly neighborhood grandmother in a floral windbreaker coat pulling a wire folding shopping cart on cracked sidewalk tiles, natural candid full-body view"),
    ("ppl_transit_driver_apose", "A city bus driver in a short-sleeve light blue uniform shirt, clip-on tie, and dark cap standing in a clean rigging A-pose with straight arms 45 degrees away from sides, full body head to toe"),
    ("ppl_motel_maid_natural", "A roadside motel housekeeper pushing a stocked linen cart along an exterior concrete balcony walkway, natural candid full-body view"),
    ("ppl_powerplant_engineer_tpose", "An industrial power plant operator in grey coveralls, yellow ear defenders, and safety boots in a symmetrical T-pose with horizontal arms, full body head to toe"),
    ("ppl_taxi_cabbie_natural", "A grizzled night-shift cab driver in a worn leather jacket with coffee cup leaning against a dented yellow fender, natural full-body street shot"),
    ("ppl_highschool_teen_apose", "A 2000s high school teenager in an oversized hooded sweatshirt, cargo shorts, tube socks, and canvas backpack in a clean rigging A-pose with straight arms 45 degrees out from sides, full body head to toe"),
    ("ppl_bar_bartender_natural", "A dive-bar bartender with tattooed forearms and black apron wiping down a scratched wooden bar top under neon signs, natural candid shot"),
    ("ppl_dock_crane_rigger_tpose", "A port dockworker in oil-stained yellow rain bibs, knit beanie, and heavy work gloves in a symmetrical T-pose with horizontal arms, full body head to toe"),
    ("ppl_tracksuit_hustler_natural", "A street guy in a faded maroon velour tracksuit and gold chain talking on a flip phone beside a payphone booth, natural full-body pose"),
]

CROWDS: list[tuple[str, str]] = [
    ("crd_crosswalk_rush", "A dense urban pedestrian crowd crossing a wide striped downtown crosswalk in opposing directions, varied coats backpacks shopping bags and jackets, eye-level street game camera"),
    ("crd_skatepark_bowl", "A lively crowd of skaters and streetwear kids hanging out around a sunken concrete skatepark bowl with graffiti walls and chain-link fence"),
    ("crd_bodega_corner_night", "A neighborhood evening crowd gathered outside a lit corner bodega and bus stop, chatting on stoops, carrying grocery bags under sodium streetlamps"),
    ("crd_flea_market_alley", "A bustling outdoor weekend flea market crowd browsing folding tables piled with old electronics, crates of records, and tools in a brick alley"),
    ("crd_subway_platform", "A commuter crowd waiting along the yellow safety strip of a gritty tiled underground subway station platform as headlights approach in the tunnel"),
    ("crd_burger_joint_line", "A hungry late-night crowd queued outside the glowing walk-in counter and patio tables of a roadside burger and fries joint"),
    ("crd_nightclub_velvet_rope", "A colorful late-night crowd lined up behind chrome stanchions under neon signs outside a gritty downtown club doorway with a bouncer"),
    ("crd_stadium_bleachers", "A packed crowd of low-poly spectators in colorful jackets cheering and waving in tiered concrete stadium bleachers"),
    ("crd_bus_terminal_concourse", "A busy crowd with duffels and rolling suitcases moving through a concrete municipal bus terminal concourse with departure boards"),
    ("crd_schoolyard_dismissal", "A crowd of students with backpacks pouring down wide stone steps out of open double school doors toward parked yellow buses"),
    ("crd_farmers_street_fair", "A daytime street-fair crowd walking past canvas vendor tents, hot-dog carts, and brick shopfronts on a closed city block"),
    ("crd_dive_bar_interior", "A smoky crowded dive bar interior filled with patrons around a pool table, wooden booths, and jukebox"),
    ("crd_gas_station_hangout", "A late-night car-meet crowd of street racers and onlookers gathered around parked coupes under a bright gas station canopy"),
    ("crd_port_shift_change", "A crowd of factory and power-plant workers in hard hats and jackets walking out through an open chain-link industrial gate at dusk"),
    ("crd_arcade_lan_hall", "A packed 2000s game arcade crowd clustered around glowing CRT candy cabinets and racing sit-down pods"),
]

VEHICLES: list[tuple[str, str]] = [
    ("veh_police_cruiser_90s", "A boxy 1990s black-and-white city police cruiser sedan with red-and-blue halogen lightbar, steel push bumper, and steel wheels, three-quarter front view on worn asphalt"),
    ("veh_skateboard_deck", "A scuffed street skateboard with chipped maple ply nose, scratched graphic underside, raw aluminum trucks, and worn white urethane wheels resting angled on a concrete curb"),
    ("veh_step_van_bodega", "A tall boxy aluminum step-side delivery van with open driver sliding door, dented chrome grille, and faded beverage decals, three-quarter front view on cracked concrete"),
    ("veh_ambulance_municipal", "A square-bodied city EMS box ambulance in weathered white and orange reflective stripes with rooftop emergency beacons, three-quarter front view on asphalt"),
    ("veh_firetruck_pumper", "A heavy red municipal pumper fire engine with chrome bumper, side hose reels, diamond-plate running boards, and roof ladder rack, three-quarter front view"),
    ("veh_zamboni_resurfacer", "A boxy white-and-blue ice rink Zamboni resurfacer vehicle with high exposed operator seat, square water tank hood, and rear conditioning sled on scuffed concrete"),
    ("veh_mobile_crane_6x6", "A heavy yellow 6-wheel hydraulic mobile crane truck with outrigger pads, operator cab, and angled Lattice/telescopic steel boom, three-quarter front view"),
    ("veh_taxi_yellow_checker", "A dented 1990s yellow city taxi sedan with black-and-white checker beltline, glowing TAXI roof sign, and rust around wheel arches, three-quarter front view"),
    ("veh_beater_sedan_rusty", "A sun-faded 1988 boxy four-door economy sedan in peeling beige paint with one primer-grey fender and steelies, three-quarter front view on asphalt"),
    ("veh_kei_truck_utility", "A tiny Japanese cab-over kei pickup truck in weathered white with drop-side bed, mudflaps, and wooden cargo crates, three-quarter front view"),
    ("veh_semi_cabover_rig", "A heavy squared-off cab-over-engine diesel semi tractor truck in faded red with twin vertical chrome exhaust stacks and fifth-wheel frame, three-quarter front view"),
    ("veh_box_truck_20ft", "A gritty 20-foot commercial cargo box truck with roll-up rear shutter, cab wind deflector, and faded rental stripe on stained concrete"),
    ("veh_garbage_rearloader", "A municipal green rear-loader sanitation garbage truck with hydraulic compaction tailgate and yellow hazard stripes, three-quarter view"),
    ("veh_muscle_coupe_80s", "A wedge-nosed 1985 V8 street muscle coupe in oxidized cherry red with black hood louvers, T-tops, and deep 5-spoke wheels, three-quarter front view"),
    ("veh_panel_van_cargo", "A windowless 1990s heavy cargo panel van in chipped dark blue paint with roof ladder rack and dented rear barn doors, three-quarter front view"),
    ("veh_pickup_4x4_square", "A lifted 1980s square-body 4x4 pickup truck in two-tone brown and tan with bed rollbar, amber cab lights, and knobby mud tires"),
    ("veh_city_bus_transit", "A 40-foot municipal transit city bus in weathered cream and teal stripes with LED route header and folding glass boarding doors"),
    ("veh_school_bus_flatnose", "A classic flat-nose yellow school bus with black rub rails, folding stop-sign arm, and black steel wheels on asphalt"),
    ("veh_dump_truck_quarry", "A heavy 10-wheel industrial dump truck with ribbed yellow steel tipper bed, rock guard visor, and mud-splattered tires"),
    ("veh_tow_truck_wrecker", "A rugged dual-rear-wheel roadside tow wrecker truck in chipped red with boom winch, amber beacon bar, and wheel-lift cradle"),
    ("veh_rally_hatch_turbo", "A compact 90s AWD turbo hatchback in mud-speckled blue and yellow rally livery with quad foglamps and white rally wheels"),
    ("veh_drift_coupe_jdm", "A low 1990s two-door JDM street drift coupe in primer grey and midnight purple with intercooler visible in front bumper cutout"),
    ("veh_station_wagon_estate", "A long boxy 1986 family station wagon in faded sage green with faux-woodgrain side paneling and roof luggage rack"),
    ("veh_minivan_90s", "A 1994 family minivan in sun-peeling teal clearcoat with sliding door track and steel hubcaps on neighborhood pavement"),
    ("veh_suv_boxy_offroad", "A boxy 4-door 1992 4WD utility SUV in charcoal grey with brush guard, roof basket, and rear tailgate spare tire"),
    ("veh_taco_food_truck", "A converted aluminum lunch food truck with propped-open side serving window awning, menu board, and rooftop propane vent"),
    ("veh_ice_cream_van", "A weathered pastel pink-and-cream neighborhood ice cream van with sliding serving window and plastic swirl cone mounted on the roof"),
    ("veh_postal_mail_truck", "A tiny boxy right-hand-drive aluminum postal mail delivery truck in white with red-and-blue stripe and sliding cab door"),
    ("veh_armored_cash_van", "A heavy slab-sided armored bank security truck in matte gunmetal grey with gun ports, steel ram bumper, and roof vents"),
    ("veh_cement_mixer_drum", "A heavy industrial concrete mixer truck with dusty striped rotating steel drum and discharge chute at the rear"),
    ("veh_street_sweeper_mini", "A compact boxy municipal street sweeper vehicle with dual spinning gutter brooms, amber strobe, and square hopper"),
    ("veh_forklift_yard", "A compact yellow industrial counterbalance forklift with scuffed black steel forks, overhead roll cage, and rear propane tank"),
    ("veh_excavator_crawler", "A tracked hydraulic construction excavator in scratched orange paint with articulated digging arm, bucket teeth, and glass cab"),
    ("veh_bulldozer_crawler", "A heavy steel-tracked crawler bulldozer in weathered yellow with scarred front push blade and rear ripper"),
    ("veh_farm_tractor_red", "An old open-cab rural diesel farm tractor in oxidized red paint with tall exhaust pipe and deep-lug rear tires"),
    ("veh_dune_buggy_scrap", "A weld-patched tubular sand-rail dune buggy with exposed rear air-cooled engine, roll cage, and knobby desert tires"),
    ("veh_limo_stretch_90s", "An extra-long 1990s black stretch town-car limousine with tinted center windows, vinyl roof, and chrome grille"),
    ("veh_lowrider_classic", "A boxy 1979 two-door coupe cruiser in metallic root-beer brown with wire wheels and whitewall tires"),
    ("veh_fuel_tanker_semi", "A brushed-aluminum cylindrical gasoline tanker trailer hitched to a boxy day-cab diesel tractor rig"),
    ("veh_snowplow_salt_truck", "A municipal orange highway dump truck fitted with an angled yellow steel snowplow blade and rear salt spinner"),
    ("veh_camper_rv_80s", "A boxy 1984 cab-over motorhome RV in cream corrugated siding with faded brown-and-orange stripes and rolled side awning"),
    ("veh_sportbike_90s", "A 1990s twin-round-headlight street sport motorcycle in scratched red-white-blue fairing parked on its kickstand"),
    ("veh_delivery_moped", "A gritty 50cc city delivery scooter moped with insulated pizza box strapped to the rear rack"),
    ("veh_bmx_street_bike", "A raw chromoly 20-inch street BMX bicycle with four axle pegs and crossbar handlebars leaning against a brick curb"),
    ("veh_monster_pickup", "A towering mud-stained pickup body mounted on giant 66-inch chevron tractor tires and tubular coilover frame"),
]

STREETS_BIRDSEYE: list[tuple[str, str]] = [
    ("str_downtown_gridlock_birdseye", "High-angle bird's-eye isometric view of a bumper-to-bumper downtown 4-way intersection traffic jam packed with yellow taxis, delivery vans, a city bus, and police car between brick buildings, crisp nearest-neighbor pixel snap"),
    ("str_overpass_bottleneck_birdseye", "Bird's-eye top-down three-quarter view of an elevated concrete highway off-ramp backed up in heavy traffic jam merging onto a gritty urban avenue below, crisp pixel-snap alignment"),
    ("str_chinatown_market_jam_birdseye", "High bird's-eye isometric view of a narrow neon-sign commercial street clogged with box trucks, mopeds, taxis, and crosswalk pedestrians, crisp pixel snap"),
    ("str_bridge_toll_jam_birdseye", "Bird's-eye overhead game view of a multi-lane steel truss bridge deck jammed with semi rigs, sedans, and buses queuing into toll booths, crisp pixel snap"),
    ("str_industrial_rail_crossing_birdseye", "Bird's-eye isometric view of an asphalt industrial road backed up with dump trucks, vans, and beaters waiting at lowered red-and-white railroad crossing gates, pixel snap"),
    ("str_strip_mall_arterial_birdseye", "High bird's-eye view of a 4-lane suburban stroad and turn-lane traffic jam lined with burger joints, gas stations, power poles, and billboards, crisp pixel snap"),
    ("str_port_container_road_birdseye", "Bird's-eye isometric view of a wet dockside road jammed with cab-over semi trucks, forklifts, and cargo vans beside stacked shipping containers and cranes, pixel snap"),
    ("str_rainy_night_avenue_birdseye", "High bird's-eye view of a slick wet night avenue traffic jam reflecting traffic lights, headlights, and neon storefronts across dark asphalt, crisp pixel snap"),
    ("str_roundabout_chaos_birdseye", "Bird's-eye overhead view of a concrete city rotary traffic circle gridlocked with transit buses, ambulance, taxis, and trucks, crisp pixel snap"),
    ("str_rural_highway_construction_birdseye", "Bird's-eye isometric view of a two-lane rural highway backed up in a single-lane flagger construction zone with cones, excavator, and pickups, pixel snap"),
    ("str_school_zone_pickup_birdseye", "High bird's-eye view of a neighborhood street jammed with yellow school buses, minivans, and crosswalk guards outside a brick school block, pixel snap"),
    ("str_alley_loading_dock_birdseye", "Bird's-eye isometric view of a tight service alley clogged with a garbage truck, delivery step-van, dumpsters, and fire escapes between tenements, pixel snap"),
]

PLACES: list[tuple[str, str]] = [
    ("plc_burger_fries_joint", f"A gritty retro roadside burger and fries fast-food joint with giant pixelated burger rooftop sign, grease vents, outdoor plastic tables, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_pot_shop_dispensary", f"A neighborhood green-painted cannabis pot shop dispensary storefront with glowing green leaf neon window sign, security camera, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_laptop_computer_store", f"A 2000s independent laptop and PC electronics store with stacked CRT monitors and chunky laptops in the display window, hand-painted repair banner, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_watch_smartwatch_jewels", f"A corner watches, smartwatches, and discount jewelry shop with illuminated glass showcases, gold signage, security grille pulled back, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_used_book_store", f"A cramped brick used bookstore storefront with sidewalk bargain book bins, wooden shelving visible deep inside, faded awning, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_corner_deli", f"A classic urban corner deli and hot pastrami shop with striped canvas awning, neon sandwich sign, beverage cooler visible inside, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_bodega_market", f"A gritty city corner bodega convenience store with fruit crates on the sidewalk, lottery stickers, AC unit dripping above, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_neighborhood_grocer", f"A medium-poly neighborhood grocery market with shopping cart corral, sale posters in plate-glass windows, tiled vestibule, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_dive_bar_tavern", f"A weathered brick corner dive bar with buzzing neon beer signs in small windows, cigarette receptacle outside, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_gentlemens_club_neon", f"A late-night roadside gentlemen's club and cabaret lounge with purple-and-pink neon marquee, portico awning, parked coupe, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_gas_station_garage", f"A gritty two-island gas station and mechanic service bay with stained concrete apron, price totem, open roll-up garage bays, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_power_plant_industrial", f"A gritty municipal electrical power plant with concrete hyperbolic cooling tower, transformer yard, smokestack, and turbine hall featuring {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_brick_apartment_walkup", f"A 5-story urban red-brick walk-up apartment building with iron fire escapes, window AC units, stoop steps, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_chain_hotel_entrance", f"A mid-rise concrete motor hotel with vertical HOTEL sign, drive-under porte-cochere canopy, luggage cart, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_public_school_front", f"A classic two-story brick public school building with flagpole, bike racks, wide concrete steps, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_24hr_laundromat", f"A fluorescent-lit corner coin laundromat with rows of front-load washing machines visible inside, folding tables, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_pawn_loan_shop", f"A gritty yellow-sign pawn and loan shop displaying guitars, power tools, and TVs behind window bars with {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_donut_coffee_shop", f"A 1980s strip-lot donut and coffee shop with giant rooftop donut sign, brown brick knee-wall, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_tire_muffler_shop", f"A hand-painted independent tire, brake, and muffler garage stacked with used rubber tires outside open hydraulic lift bays and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_rural_general_store", f"A weathered rural highway general store and bait shop with gravel lot, wooden porch, ice chest, propane cage, and {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_rural_barn_farmstead", f"A weathered red timber rural barn and galvanized grain silo beside a dirt track and wooden fence with wide open sliding barn doors showing hay loft depth inside"),
    ("plc_video_arcade_center", f"A dim neon cyber-alley video arcade storefront lined with glowing CRT cabinets visible right through {NO_FAKE_DOORS_CLAUSE}"),
    ("plc_hardware_lumber_store", f"A neighborhood hardware and paint store displaying wheelbarrows, ladders, and tool racks beside {NO_FAKE_DOORS_CLAUSE}"),
]


def build_manifest() -> dict:
    total_cycles = max(len(PEOPLE), len(CROWDS), len(VEHICLES), len(STREETS_BIRDSEYE), len(PLACES))
    jobs: list[dict] = []
    seed_cursor = 51200

    for cycle in range(total_cycles):
        p_id, p_prompt = PEOPLE[cycle % len(PEOPLE)]
        c_id, c_prompt = CROWDS[cycle % len(CROWDS)]
        v_id, v_prompt = VEHICLES[cycle % len(VEHICLES)]
        s_id, s_prompt = STREETS_BIRDSEYE[cycle % len(STREETS_BIRDSEYE)]
        b_id, b_prompt = PLACES[cycle % len(PLACES)]

        quintet = [
            ("person", "people", p_id, p_prompt),
            ("crowd", "people", c_id, c_prompt),
            ("vehicle", "cars", v_id, v_prompt),
            ("street_birdseye", "world", s_id, s_prompt),
            ("place_building", "world", b_id, b_prompt),
        ]

        for mode in ("normal", "extra_dither_grungy"):
            style_tail = STYLE_NORMAL if mode == "normal" else STYLE_GRUNGY
            lora_weight = 0.95 if mode == "normal" else 1.10
            dither_cfg = (
                {"pixel_step": 1, "strength": 8.25, "contrast": 1.0, "crush": 0.0, "bits": 5}
                if mode == "normal"
                else {"pixel_step": 2, "strength": 16.0, "contrast": 1.0, "crush": 0.0, "bits": 5}
            )
            for slot_kind, deck, base_id, raw_prompt in quintet:
                seed_cursor += 1
                jobs.append({
                    "job_id": f"c{cycle + 1:02d}_{mode}_{base_id}",
                    "cycle": cycle + 1,
                    "mode": mode,
                    "category": slot_kind,
                    "archetype_id": base_id,
                    "deck": deck,
                    "seed": seed_cursor,
                    "lora_weight": lora_weight,
                    "prompt": f"{raw_prompt}. {style_tail}",
                    "dither": dither_cfg,
                })

    return {
        "schema_version": 1,
        "description": "Kolmogorov Night Factory — 5-slot interleaved PS2/Dreamcast++ work queue (normal LoRA + extra-dither grungy waves)",
        "defaults": {
            "width": 512,
            "height": 512,
            "steps": 8,
            "cfg": 1.0,
        },
        "stats": {
            "unique_people": len(PEOPLE),
            "unique_crowds": len(CROWDS),
            "unique_vehicles": len(VEHICLES),
            "unique_streets_birdseye": len(STREETS_BIRDSEYE),
            "unique_places": len(PLACES),
            "cycles_per_mode": total_cycles,
            "total_jobs": len(jobs),
        },
        "jobs": jobs,
    }


def main() -> None:
    manifest = build_manifest()
    OUT_PATH.write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest["stats"], indent=2))
    print(f"WROTE {OUT_PATH} ({len(manifest['jobs'])} queued jobs)")


if __name__ == "__main__":
    main()
