"""c12_scene_city — Walkable C12 City Block (Shinobi PS2 x Dreamcast++ / NoFog).

Assembles the 6x6m road network, 12-gon curbed sidewalks, multi-story Shinobi Edo
shrine/teahouse, Dreamcast Azure/Brutalist Tower, elevated glass skywalk across
the street, Streamline Chrome Diner, and Industrial Rollup Garage with furnished
interiors and street props.

PLACEMENTS = (module_id, x_mm, y_mm, rz_deg, z_mm, rx_deg).
"""
import importlib.util
from pathlib import Path

import sand3d as s3d

PROGRAMS = Path(__file__).resolve().parents[2] / "sand3d" / "programs"
T = 3000  # 3.0 m C12 module, mm

ROADS_AND_SIDEWALKS = [
    # -- main north-south & east-west 6x6m road intersection -------------------
    ("road_intersect_6x6",    0,      0,   0, 0, 0),
    ("road_crosswalk_6x6",    0,   6000,   0, 0, 0),
    ("road_straight_6x6",     0,  12000,   0, 0, 0),
    ("road_crosswalk_6x6",    0,  -6000,   0, 0, 0),
    ("road_straight_6x6",     0, -12000,   0, 0, 0),
    ("road_crosswalk_6x6", 6000,      0,  90, 0, 0),
    ("road_crosswalk_6x6",-6000,      0,  90, 0, 0),
    # -- 12-gon curbed corners & 3x6m sidewalks -------------------------------
    ("sidewalk_corner_r3",  4500,  4500,   0, 0, 0),
    ("sidewalk_corner_r3", -4500,  4500,  90, 0, 0),
    ("sidewalk_corner_r3", -4500, -4500, 180, 0, 0),
    ("sidewalk_corner_r3",  4500, -4500, -90, 0, 0),
    ("sidewalk_ramp_3x6",   4500,  9000,   0, 0, 0),
    ("sidewalk_3x6",        4500, 15000,   0, 0, 0),
    ("sidewalk_ramp_3x6",  -4500,  9000, 180, 0, 0),
    ("sidewalk_3x6",       -4500, 15000, 180, 0, 0),
    ("sidewalk_ramp_3x6",   4500, -9000,   0, 0, 0),
    ("sidewalk_ramp_3x6",  -4500, -9000, 180, 0, 0),
]

BUILDINGS = [
    # -- NW Block: Shinobi Neo-Edo Shrine & Shoji Teahouse (2 storeys) ---------
    ("found_sq_3x3",            -7500,  7500,   0,    0, 0),
    ("found_sq_3x3",            -7500, 10500,   0,    0, 0),
    ("wall_neon_shrine_gate",   -6000,  7500,  90,  200, 0),
    ("wall_shoji_sliding_door", -6000, 10500,  90,  200, 0),
    ("wall_shrine_lacquer",     -9000,  7500, -90,  200, 0),
    ("wall_shoji_lattice",      -9000, 10500, -90,  200, 0),
    ("wall_obsidian_steel",     -7500,  6000,   0,  200, 0),
    ("wall_obsidian_steel",     -7500, 12000, 180,  200, 0),
    ("floor_sq_3x3",            -7500,  7500,   0, 3200, 0),
    ("floor_sq_3x3",            -7500, 10500,   0, 3200, 0),
    ("wall_shinobi_balcony",    -6000,  7500,  90, 3400, 0),
    ("wall_curved_eave_parapet",-6000, 10500,  90, 3400, 0),
    ("roof_flat_3x3",           -7500,  7500,   0, 6400, 0),
    ("roof_flat_3x3",           -7500, 10500,   0, 6400, 0),
    # -- NE Block: Dreamcast Azure/Brutalist Tower (2 storeys + Skywalk) -------
    ("found_sq_3x3",             7500,  7500,   0,    0, 0),
    ("found_sq_3x3",             7500, 10500,   0,    0, 0),
    ("wall_marquee_lobby",       6000,  7500, -90,  200, 0),
    ("wall_curtain_azure",       6000, 10500, -90,  200, 0),
    ("wall_brutalist_ribbed",    9000,  7500,  90,  200, 0),
    ("wall_brutalist_ribbed",    9000, 10500,  90,  200, 0),
    ("wall_tower_pilaster",      7500,  6000,   0,  200, 0),
    ("wall_tower_ribbon_win",    7500, 12000, 180,  200, 0),
    ("floor_sq_3x3",             7500,  7500,   0, 3200, 0),
    ("floor_sq_3x3",             7500, 10500,   0, 3200, 0),
    ("wall_curtain_azure",       6000,  7500, -90, 3400, 0),
    ("wall_tower_ribbon_win",    6000, 10500, -90, 3400, 0),
    ("roof_flat_3x3",            7500,  7500,   0, 6400, 0),
    ("roof_flat_3x3",            7500, 10500,   0, 6400, 0),
    # -- Elevated Glass Skywalk spanning across the north street at z=3400 -----
    ("floor_sq_3x3",            -1500,  9000,   0, 3200, 0),
    ("floor_sq_3x3",             1500,  9000,   0, 3200, 0),
    ("wall_skywalk_glass",      -1500,  7500,   0, 3400, 0),
    ("wall_skywalk_glass",       1500,  7500,   0, 3400, 0),
    ("wall_skywalk_glass",      -1500, 10500, 180, 3400, 0),
    ("wall_skywalk_glass",       1500, 10500, 180, 3400, 0),
    # -- SW Block: Streamline Chrome Diner & Arcade ----------------------------
    ("found_sq_3x3",            -7500, -7500,   0,    0, 0),
    ("wall_diner_chrome",       -6000, -7500,  90,  200, 0),
    ("wall_shopfront_open",     -7500, -6000, 180,  200, 0),
    ("wall_alley_service",      -9000, -7500, -90,  200, 0),
    ("wall_civic_brick_red",    -7500, -9000,   0,  200, 0),
    ("roof_flat_3x3",           -7500, -7500,   0, 3200, 0),
    # -- SE Block: Industrial Rollup Garage & Service Bay ----------------------
    ("found_sq_3x3",             7500, -7500,   0,    0, 0),
    ("wall_garage_rollup",       6000, -7500, -90,  200, 0),
    ("wall_gas_station_bay",     7500, -6000, 180,  200, 0),
    ("wall_corrugated_steel",    9000, -7500,  90,  200, 0),
    ("wall_corrugated_steel",    7500, -9000,   0,  200, 0),
    ("roof_flat_3x3",            7500, -7500,   0, 3200, 0),
]

PROPS = [
    # -- Street furniture & Vice neon -----------------------------------------
    ("vice_streetlamp_deco",     4200,  4200,   0, 150, 0),
    ("vice_streetlamp_deco",    -4200,  4200,   0, 150, 0),
    ("vice_streetlamp_deco",    -4200, -4200,   0, 150, 0),
    ("vice_streetlamp_deco",     4200, -4200,   0, 150, 0),
    ("vice_palm_planter",        4800, 11500,   0, 150, 0),
    ("vice_palm_planter",       -4800, 11500,   0, 150, 0),
    ("vice_payphone_booth",      4800,  6200, -90, 150, 0),
    ("prop_vending_soda",       -5400,  6200,  90, 150, 0),
    ("prop_vending_snack",      -5400,  7200,  90, 150, 0),
    # -- Diner interior -------------------------------------------------------
    ("prop_diner_booth",        -7500, -7500,   0, 200, 0),
    ("prop_arcade_cabinet",     -8300, -6800,  90, 200, 0),
    ("vice_jukebox_neon",       -8300, -8200,  90, 200, 0),
    # -- Garage interior & alley ----------------------------------------------
    ("prop_workbench_tier2",     8200, -7500, -90, 200, 0),
    ("prop_tool_cupboard",       7500, -8400,   0, 200, 0),
    ("prop_steel_barrel",        6800, -8300,   0, 200, 0),
    ("vice_dumpster_hinged",    -9800, -7500, -90,   0, 0),
]

PLACEMENTS = ROADS_AND_SIDEWALKS + BUILDINGS + PROPS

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
    return s3d.assembly("c12_scene_city", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_scene_city.glb")
