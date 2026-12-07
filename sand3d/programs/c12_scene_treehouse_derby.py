"""c12_scene_treehouse_derby — Walkable & Driveable C12 Treefort Clubhouse, North Woods & Downhill Soapbox Derby Course.

Assembles all 29 Step 18 pieces on the exact 3.0 m C12 lattice:
1. Downhill C12 Hill Street Racetrack (North to South along X = 0):
   - Elevated Start Deck at z = 4500 mm (`derby_start_ramp_3x6` at y = 18000, z = 4500)
   - `road_hill_crest_6x6` (y = 12000, z = 3000..4600)
   - `road_hill_slope_6x6` (y = 6000, z = 1500..3100) + `sidewalk_hill_slope_3x6`
   - `road_hill_toe_6x6` (y = 0, z = 0..1600) + `sidewalk_hill_slope_3x6`
   - Flat Run-Out & Finish Line (`road_straight_6x6` at y = -6000, `road_crosswalk_6x6` at y = -12000)
   - `derby_finish_arch_6x6` straddling the finish line at y = -10000 with live `banner_flap`!
2. Elevated C12 Treehouse & Sandlot/Rascals Clubhouse Complex (East Woods, X in [6000, 12000]):
   - Two old-growth `tree_trunk_pillar_3x3` trunks at (6000, 6000) and (12000, 6000) connected by a walkable `bridge_rope_plank_3x3` suspension bridge at (9000, 6000, z = 3200)!
   - Elevated `found_treehouse_deck_3x3` decks at z = 3000 with `wall_clubhouse_door_3x3` (`leaf_hinge`), `wall_clubhouse_shutter_3x3` (`shutter_flap`), `wall_clubhouse_plank_3x3`, `ladder_rope_3m`, `prop_tree_stump_table`, and crowned by `tree_canopy_umbrella_cap_3x3` at z = 6400!
   - Ground-level Little Rascals He-Man Clubhouse at (-7500, 0) with stepped C12 hill houses along the western slope.
3. All 5 Doorless Hop-In Pine Derby Racer Variations + Click-Clack Impact-Breakaway Gadgets + Felled 3m Log-Car Chassis:
   - `veh_derby_racer_1p`, `veh_derby_racer_2p`, `veh_derby_bathtub_1p`, `veh_derby_crate_rod_1p`, `veh_derby_firetruck_2p`, and `prop_log_chassis_3m` arrayed down the hill course with socketed gadgets (`gadget_pinwheel_spinner`, `gadget_kite_ribbon_tail`, `gadget_exhaust_bubbles`, `gadget_exhaust_smokestack`, `gadget_lightbar_siren`, `gadget_party_disco_neon`, `gadget_wheel_spike_hub`)!

PLACEMENTS = (module_id, x_mm, y_mm, rz_deg, z_mm, rx_deg).
"""
import importlib.util
from pathlib import Path

import sand3d as s3d

PROGRAMS = Path(__file__).resolve().parents[2] / "sand3d" / "programs"

DOWNHILL_TRACK = [
    # -- Exact-Math C12 Hill Street Racetrack (4.5m -> 3.0m -> 1.5m -> 0.0m) ---
    ("derby_start_ramp_3x6",       0,  18000,   0, 4500, 0),
    ("road_hill_crest_6x6",        0,  12000,   0, 3000, 0),
    ("road_hill_slope_6x6",        0,   6000,   0, 1500, 0),
    ("road_hill_toe_6x6",          0,      0,   0,    0, 0),
    ("road_straight_6x6",          0,  -6000,   0,    0, 0),
    ("road_crosswalk_6x6",         0, -12000,   0,    0, 0),
    ("derby_finish_arch_6x6",      0, -10000,   0,  100, 0),
    ("derby_winners_podium_3x3",4500, -10500, -90,  150, 0),
    # -- Hill Sidewalks & Bottom Curbs -----------------------------------------
    ("sidewalk_hill_slope_3x6", 4500,   6000,   0, 1500, 0),
    ("sidewalk_hill_slope_3x6",-4500,   6000, 180, 1500, 0),
    ("sidewalk_hill_slope_3x6", 4500,      0,   0,    0, 0),
    ("sidewalk_hill_slope_3x6",-4500,      0, 180,    0, 0),
    ("sidewalk_driveway_3x6",   4500,  -6000,   0,    0, 0),
    ("sidewalk_driveway_3x6",  -4500,  -6000, 180,    0, 0),
]

TREEHOUSE_AND_CLUBHOUSE = [
    # -- Twin Elevated C12 Treefort Towers & Rope Suspension Bridge (East Woods)
    ("tree_trunk_pillar_3x3",       7500,   6000,   0,    0, 0),
    ("found_treehouse_deck_3x3",    7500,   6000,   0, 3000, 0),
    ("wall_clubhouse_door_3x3",     7500,   4500,   0, 3400, 0),
    ("wall_clubhouse_shutter_3x3",  6000,   6000, -90, 3400, 0),
    ("wall_clubhouse_plank_3x3",    7500,   7500, 180, 3400, 0),
    ("tree_canopy_umbrella_cap_3x3",7500,   6000,   0, 6400, 0),
    ("ladder_rope_3m",              7500,   4300,   0,  400, 0),
    # -- Rope Suspension Bridge at z = 3200 connecting to East Lookout Tree ----
    ("bridge_rope_plank_3x3",      10500,   6000,   0, 3200, 0),
    ("tree_trunk_pillar_3x3",      13500,   6000,   0,    0, 0),
    ("found_treehouse_deck_3x3",   13500,   6000,   0, 3000, 0),
    ("wall_clubhouse_shutter_3x3", 13500,   4500,   0, 3400, 0),
    ("wall_clubhouse_plank_3x3",   15000,   6000,  90, 3400, 0),
    ("tree_canopy_umbrella_cap_3x3",13500,  6000,   0, 6400, 0),
    ("prop_tree_stump_table",      13500,   6000,   0, 3400, 0),
    # -- Ground-Level Sandlot / Little Rascals Clubhouse (West Roadside) -------
    ("found_sq_3x3",               -7500,  -6000,   0,    0, 0),
    ("wall_clubhouse_door_3x3",    -6000,  -6000,  90,  200, 0),
    ("wall_clubhouse_shutter_3x3", -7500,  -4500, 180,  200, 0),
    ("wall_clubhouse_plank_3x3",   -9000,  -6000, -90,  200, 0),
    ("wall_clubhouse_plank_3x3",   -7500,  -7500,   0,  200, 0),
    ("roof_gable_3x3",             -7500,  -6000,   0, 3200, 0),
    ("prop_tree_stump_table",      -7500,  -6000,   0,  200, 0),
    # -- Whimsical North Woods Umbrella Pine Forest & Felled 3m Log Chassis ----
    ("tree_pine_umbrella_3x3",     -7500,   3000,   0, 1500, 0),
    ("tree_pine_umbrella_3x3",     -7500,   9000,  30, 3000, 0),
    ("tree_pine_umbrella_3x3",      7500,  12000, -30, 3000, 0),
    ("tree_pine_umbrella_3x3",      7500,  -3000,   0,    0, 0),
    ("prop_log_chassis_3m",         7500,  -6500,   0,    0, 0),
]

DERBY_FLEET_AND_GADGETS = [
    # -- 5 Doorless Hop-In Pine Derby Racer Variations Racing Downhill! --------
    # 1. Start Ramp: 2-Person Co-op Smash Racer ready to drop the gate
    ("veh_derby_racer_2p",             0,  17500,   0, 5700, 0),
    # 2. Upper Hill Crest: 1-Person "The Blur" Pine Derby Racer
    ("veh_derby_racer_1p",         -1400,  11500,   0, 4200, 0),
    # 3. Mid Hill Slope: "The Suds Scrambler" Cast-Iron Bathtub Racer
    ("veh_derby_bathtub_1p",        1350,   5800,   0, 2300, 0),
    # 4. Lower Hill Toe: "The Orange Crate Special" Barrel-Nose Hot Rod
    ("veh_derby_crate_rod_1p",     -1300,   -500,   0,  250, 0),
    # 5. Finish Line Sprint: "Hook & Ladder #9" 2-Person Fire-Engine Derby Wagon
    ("veh_derby_firetruck_2p",      1200,  -7200,   0,  100, 0),
    # 6. Compact Class: "The Red Flyer" Stamped-Steel Toy Wagon Soapbox
    ("veh_derby_radio_wagon_1p",    1400,  14000,   0, 3600, 0),
    # 7. Aero Class: "Appliance Box Apollo" Cardboard Refrigerator Box Rocket
    ("veh_derby_cardboard_rocket_1p",-1350, 3200,   0, 1100, 0),
    # 8. Colin Khorn Heavyweight Class: "The Valhalla Cask" Viking Beer-Keg Brawler
    ("veh_derby_viking_keg_1p",     1350,  -1500,   0,  100, 0),
    # 9. Loot-Hauler Class: "The Checkout Blitz" Twin-Cooler Shopping Trolley Wagon
    ("veh_derby_shopping_trolley_2p",-1300,-12200,  0,  100, 0),
    # -- Click-Clack Impact-Breakaway Derby Gadgets (Mounted & Flying Across Finish!)
    ("gadget_pinwheel_spinner",    -1400,  10600,   0, 4900, 0),
    ("gadget_kite_ribbon_tail",        0,  18800,   0, 6400, 0),
    ("gadget_exhaust_bubbles",      1350,   6800,   0, 2900, 0),
    ("gadget_exhaust_smokestack",  -1300,    400,   0,  900, 0),
    ("gadget_lightbar_siren",       1200,  -7000,   0, 1350, 0),
    ("gadget_party_disco_neon",    -1100,  -9800,   0,  100, 0),
    ("gadget_wheel_spike_hub",       450, -10200,   0,  100, 0),
    # -- 6 Whacky Dreamcast/PS2 Downhill Street Crash Obstacles ----------------
    ("obs_banana_crate_spill",       200,   8800,   0, 2400, 0),
    ("obs_fire_hydrant_geyser",     3400,   3200, -90, 1050, 0),
    ("obs_lemonade_stand_destructible",-3800,-2200, 90, 150, 0),
    ("obs_shopping_cart_rogue",     -200,  -3400,   0,  100, 0),
    ("obs_manhole_pop_hazard",      1100,  -4600,   0,  100, 0),
    ("obs_roadwork_sawhorse_barricade",-1200,-8200, 0,  100, 0),
    # -- 3 Backyard Derby @khr3/launchers Loot Weapons -------------------------
    ("launcher_potato_cannon",      7500,   5200,   0, 3400, 0),
    ("launcher_paintball_marker",  13500,   6000,  90, 4150, 0),
    ("launcher_water_balloon_slingshot",-7500,-6000,0,  950, 0),
]

PLACEMENTS = DOWNHILL_TRACK + TREEHOUSE_AND_CLUBHOUSE + DERBY_FLEET_AND_GADGETS

_CACHE = {}


def _module(mod_id):
    if mod_id not in _CACHE:
        spec = importlib.util.spec_from_file_location(mod_id, PROGRAMS / f"{mod_id}.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        _CACHE[mod_id] = m
    return _CACHE[mod_id]


def put(mod_id, x, y, rz=0.0, z=0.0, rx=0.0):
    obj = _module(mod_id).build()
    if rx:
        s3d.at(obj, rx=rx)
    if rz:
        s3d.at(obj, rz=rz)
    f = {s: s3d.bbox(obj, s).origin for s in ("-X", "+X", "-Y", "+Y", "-Z", "+Z")}
    cx = (f["+X"][0] + f["-X"][0]) / 2.0
    cy = (f["+Y"][1] + f["-Y"][1]) / 2.0
    zmin = f["-Z"][2]
    s3d.transform(obj, x=x - cx, y=y - cy, z=z - zmin)
    return obj


def build():
    parts = [put(*p) for p in PLACEMENTS]
    return s3d.assembly("c12_scene_treehouse_derby", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_scene_treehouse_derby.glb")
