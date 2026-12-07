"""c12_scene_skatepark — Walkable & Driveable THPS × C12 Skatepark, Warehouse Roll-In & Roadside Gas Plaza.

Assembles all 15 C12 Skatepark & Ride pieces (Wave 1 + Wave 2 THPS Expansion):
- THPS1 Warehouse Roll-In Chute & Secret Room Glass Arch (`skate_rollin_channel_3x3`)
- THPS Warehouse 6x3m Big Halfpipe (`skate_halfpipe_channel_6x3`) + hovering Secret VHS Tape (`prop_thps_secret_tape`)
- North Clover / Pool Bowl (`skate_bowl_corner_sq_3x3`, `skate_bowl_hip_sq_3x3` 90-deg outside hip, `skate_qp_3x3`, `skate_qp_tall_3x3`)
- Spine Transfer (`skate_spine_3x3`) into the THPS School II Street Courtyard (`skate_stairs_hubba_rail_3x3` 7-stair + twin hubbas + yellow down-rail, `skate_kinked_rail_table_3x3` kinked flatbar + school picnic table, `skate_funbox_ledge_3x3`, `skate_rail_flat_3x3`, `skate_bank_3x3`)
- C12 60-degree Triangle Honeycomb Annex (`skate_bowl_corner_tri_3m`, `skate_volcano_tri_3m` 3-sided C12 triangular volcano, `found_tri_3m`)
- Longline Roadside Service Station (`S_Driveway_3x6`, `gas-canopy-roof`, `gas-pump-twin`, `neon-petro-sign`, `L_LightPole_12gon`, `wall_garage_rollup`, `wall_diner_chrome`) and rideable `prop_skateboard` + `prop_scooter`.

PLACEMENTS = (module_id, x_mm, y_mm, rz_deg, z_mm, rx_deg).
"""
import importlib.util
from pathlib import Path

import sand3d as s3d

PROGRAMS = Path(__file__).resolve().parents[2] / "sand3d" / "programs"

ROADS_AND_FORECOURT = [
    # -- Highway & Driveway Apron into the Roadside Skate Plaza + Gas Stop -----
    ("road_straight_6x6",      -9000, -6000,   0,   0, 0),
    ("road_crosswalk_6x6",     -9000,     0,   0,   0, 0),
    ("road_straight_6x6",      -9000,  6000,   0,   0, 0),
    ("sidewalk_driveway_3x6",  -4500, -6000, 180,   0, 0),
    ("sidewalk_ramp_3x6",      -4500,     0, 180,   0, 0),
    ("sidewalk_driveway_3x6",  -4500,  6000, 180,   0, 0),
    # -- Roadside Petrol Canopy & Island (West Forecourt) ----------------------
    ("gas_canopy_roof",        -4500, -6000,  90, 150, 0),
    ("gas_pump_twin",          -4500, -6000,  90, 150, 0),
    ("neon_petro_sign",        -4800, -9800,   0,   0, 0),
    ("light_pole_12gon",       -5200,  3200, -90, 150, 0),
    ("light_pole_12gon",       -5200, -2800, -90, 150, 0),
]

SKATE_BOWL_AND_PLAZA = [
    # -- THPS1 Warehouse Roll-In Chute & Secret Room Arch (North-Center y=12000)
    ("skate_rollin_channel_3x3",  3000, 12000,   0,   0, 0),
    ("skate_qp_tall_3x3",            0, 12000,   0,   0, 0),
    ("skate_qp_tall_3x3",         6000, 12000,   0,   0, 0),
    # -- North Clover / Pool Bowl + Outside Hip Corner (y in [3000, 9000]) -----
    ("skate_bowl_corner_sq_3x3",  6000,  9000,   0,   0, 0),
    ("found_sq_3x3",              3000,  9000,   0,   0, 0),
    ("skate_bowl_corner_sq_3x3",     0,  9000,  90,   0, 0),
    ("skate_qp_3x3",              6000,  6000, -90,   0, 0),
    ("found_sq_3x3",              3000,  6000,   0,   0, 0),
    ("skate_qp_tall_3x3",            0,  6000,  90,   0, 0),
    # -- Spine Transfer + 90-deg Outside Bowl Hip + School II 7-Stair Set ------
    ("skate_spine_3x3",           3000,  3000,   0,   0, 0),
    ("skate_bowl_hip_sq_3x3",     6000,  3000, -90,   0, 0),
    ("skate_stairs_hubba_rail_3x3",  0,  3000,   0,   0, 0),
    # -- Center THPS Street Course (Funbox, Kinked Rail + Picnic Table, Flatbar)
    ("skate_funbox_ledge_3x3",    3000,     0,   0,   0, 0),
    ("skate_kinked_rail_table_3x3",  0,     0,   0,   0, 0),
    ("skate_rail_flat_3x3",       6000,     0,  90,   0, 0),
    # -- South End: THPS Warehouse 6x3m Big Halfpipe + Secret VHS Tape ---------
    ("skate_halfpipe_channel_6x3",1500, -3000,   0,   0, 0),
    ("skate_bowl_corner_sq_3x3",  6000, -3000, -90,   0, 0),
    # -- C12 60-deg Triangle Honeycomb Annex (East Edge x = 7500 + 750*sqrt(3))
    ("skate_bowl_corner_tri_3m",  8799.038,  6000, -90,   0, 0),
    ("skate_volcano_tri_3m",      8799.038,  3000, -90,   0, 0),
    ("found_tri_3m",              8799.038,     0, -90,   0, 0),
]

PROSHOP_AND_PROPS = [
    # -- Trackside Skate Pro-Shop & Rollup Service Bay (SE corner) -------------
    ("found_sq_3x3",                 0, -7500,   0,    0, 0),
    ("found_sq_3x3",              3000, -7500,   0,    0, 0),
    ("wall_shopfront_open",          0, -6000,   0,  200, 0),
    ("wall_garage_rollup",        3000, -6000,   0,  200, 0),
    ("wall_diner_chrome",        -1500, -7500, -90,  200, 0),
    ("wall_corrugated_steel",     4500, -7500,  90,  200, 0),
    ("wall_obsidian_steel",          0, -9000, 180,  200, 0),
    ("wall_obsidian_steel",       3000, -9000, 180,  200, 0),
    ("roof_flat_3x3",                0, -7500,   0, 3200, 0),
    ("roof_flat_3x3",             3000, -7500,   0, 3200, 0),
    # -- THPS Secret VHS Tape Suspended Above the Big Halfpipe & Spine! --------
    ("prop_thps_secret_tape",     1500, -3000,   0,  200, 0),
    ("prop_thps_secret_tape",     3000,  3000,   0, 1500, 0),
    # -- Rides & Plaza Props ---------------------------------------------------
    ("prop_skateboard",           3000,  5800,  15,  200, 0),
    ("prop_skateboard",            400,   450, -30,  200, 0),
    ("prop_scooter",              -500,  -450,  25,  200, 0),
    ("prop_scooter",              2400, -5400,   0,  200, 0),
    ("prop_vending_soda",        -1100, -8300,  90,  200, 0),
    ("prop_arcade_cabinet",        400, -8300,   0,  200, 0),
    ("vice_palm_planter",        -2400,  4500,   0,    0, 0),
    ("vice_dumpster_hinged",      5600, -7500,  90,    0, 0),
]

PLACEMENTS = ROADS_AND_FORECOURT + SKATE_BOWL_AND_PLAZA + PROSHOP_AND_PROPS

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
    return s3d.assembly("c12_scene_skatepark", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_scene_skatepark.glb")
