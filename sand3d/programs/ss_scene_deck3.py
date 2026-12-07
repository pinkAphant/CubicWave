"""ss_scene_deck3 — the assembled crew-quarters deck, built from the ss_* kit.

A 3x3-tile corridor ring (L corners, one viewport corridor, three door
corridors) around an open courtyard garden, with four wings: an airlock
vestibule east (corridor_end + the hatch door), a med bay west (open room +
sealed cell), a mess room north (open room) leading to a bunk room (sealed
cell), and a cargo bay south (open room + sealed tank store). Furniture,
ceiling fixtures and roof/courtyard solar placed per tile. Everything
floor-seated on the 3.0 m grid; rotations are exact quarter turns; solar
arrays lie flat (rx=90) on roofs and the courtyard pad.

Exported by sand3d/build_scene.py (not the per-piece queue gate — this is an
assembly scene, like tools/build_doors.py). PLACEMENTS is the single source
of truth: (module_id, x_mm, y_mm, rz_deg, z_mm, rx_deg) at tile centres
(3000 * i, 3000 * j).
"""
import importlib.util
import math
from pathlib import Path

import sand3d as s3d

PROGRAMS = Path(__file__).resolve().parents[2] / "sand3d" / "programs"
T = 3000  # tile pitch, mm

PLACEMENTS = [
    # -- corridor ring (3x3 perimeter) ---------------------------------------
    ("ss_corridor_l",      0 * T, 0 * T, -90, 0, 0),   # corner: mouths +X +Y
    ("ss_corridor_window", 1 * T, 0 * T,   0, 0, 0),   # viewport north -> courtyard
    ("ss_corridor_l",      2 * T, 0 * T,   0, 0, 0),   # corner: mouths -X +Y
    ("ss_corridor_door",   2 * T, 1 * T, -90, 0, 0),   # door east -> vestibule
    ("ss_corridor_l",      2 * T, 2 * T,  90, 0, 0),   # corner: mouths -X -Y
    ("ss_corridor_door",   1 * T, 2 * T,   0, 0, 0),   # door north -> mess room
    ("ss_corridor_l",      0 * T, 2 * T, 180, 0, 0),   # corner: mouths +X -Y
    ("ss_corridor_door",   0 * T, 1 * T,  90, 0, 0),   # door west -> med bay
    # -- wings ---------------------------------------------------------------
    ("ss_corridor_end",    3 * T, 1 * T,   0, 0, 0),   # east vestibule, sealed +X
    ("ss_hatch_airlock",   3 * T - 900, 1 * T, 90, 0, 0),  # interior airlock door
    ("ss_room_open",       1 * T, 3 * T,  90, 0, 0),   # mess room: open north/south
    ("ss_room_cell_door",  1 * T, 4 * T, -90, 0, 0),   # bunk room: door south
    ("ss_room_open",      -1 * T, 1 * T,   0, 0, 0),   # med bay: open east/west
    ("ss_room_cell_door", -2 * T, 1 * T,   0, 0, 0),   # sealed west cell: door east
    ("ss_room_open",       1 * T, -1 * T, 90, 0, 0),   # cargo bay: open north/south
    ("ss_room_cell_door",  1 * T, -2 * T, 90, 0, 0),   # sealed tank store: door north
    # -- mess room (tile 1,3: x 1500..4500, y 7500..10500) --------------------
    ("ss_table_mess",      3000,  9000, 0, 0, 0),
    ("ss_bench",           2100,  9000, 90, 0, 0),
    ("ss_bench",           3900,  9000, 90, 0, 0),
    ("ss_console_holo",    3000,  9900, 0, 0, 0),
    ("ss_chair",           3650,  8450, 180, 0, 0),
    ("ss_stool",           2400,  8450, 0, 0, 0),
    ("ss_plant_hydro",     1850, 10150, 0, 0, 0),
    ("ss_light_fixture",   3000,  9000, 0, 2800, 0),
    # -- bunk room (tile 1,4: x 1500..4500, y 10500..13500) -------------------
    ("ss_bed_bunk_lower",  3000, 11250, 90, 0, 0),
    ("ss_bed_bunk_lower",  3000, 12500, 90, 0, 0),
    ("ss_locker",          3000, 13050, 0, 0, 0),
    ("ss_light_fixture",   3000, 12000, 0, 2800, 0),
    # -- med bay (tile -1,1: x -4500..-1500, y 1500..4500) --------------------
    ("ss_bed_medic",      -3000,  3000, 0, 0, 0),
    ("ss_console_bedside",-1900,  2100, 0, 0, 0),
    ("ss_monitor_panel",  -1900,  4260, 180, 0, 0),
    ("ss_light_fixture",  -3000,  3000, 0, 2800, 0),
    # -- cargo bay (tile 1,-1: x 1500..4500, y -4500..-1500) ------------------
    ("ss_rack_cargo",      2000, -3000, 90, 0, 0),
    ("ss_rack_food",       3700, -3000, 0, 0, 0),
    ("ss_crate_small",     2400, -2100, 0, 0, 0),
    ("ss_crate_small",     3900, -2100, 0, 0, 0),
    ("ss_canister_fuel",   3000, -3900, 0, 0, 0),
    ("ss_tank_oxygen",     3900, -3900, 0, 0, 0),
    ("ss_ladder",          4250, -3000, 90, 0, 0),
    ("ss_light_fixture",   3000, -3000, 0, 2800, 0),
    # -- vestibule (tile 3,1: x 7500..10500, y 1500..4500) --------------------
    ("ss_crate_small",     8600,  2200, 0, 0, 0),
    ("ss_light_fixture",   9000,  3000, 0, 2800, 0),
    # -- ring corridor lights -------------------------------------------------
    ("ss_light_fixture",   3000,     0, 0, 2800, 0),
    ("ss_light_fixture",   6000,  6000, 0, 2800, 0),
    ("ss_light_fixture",      0,  6000, 0, 2800, 0),
    # -- roofs + courtyard garden ---------------------------------------------
    ("ss_solar_panel",     3000, 12000, 0, 3000, 90),
    ("ss_solar_panel",     3000, -6000, 0, 3000, 90),
    ("ss_solar_panel",    -6000,  3000, 0, 3000, 90),
    ("ss_solar_panel",     3000,  3000, 0,    0, 90),   # courtyard pad
    ("ss_plant_hydro",     2400,  2500, 0,  100, 0),   # on the pad
    ("ss_stool",           3600,  2600, 0,  100, 0),
    ("ss_bench",           3000,  3400, 0,  100, 0),
]

_CACHE = {}


def _module(mod_id):
    if mod_id not in _CACHE:
        spec = importlib.util.spec_from_file_location(mod_id, PROGRAMS / f"{mod_id}.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        _CACHE[mod_id] = m
    return _CACHE[mod_id]


def _centre(obj):
    fx = {s: s3d.bbox(obj, s).origin for s in ("-X", "+X", "-Y", "+Y")}
    return ((fx["+X"][0] + fx["-X"][0]) / 2.0, (fx["+Y"][1] + fx["-Y"][1]) / 2.0)


def put(mod_id, x, y, rz=0.0, z=0.0, rx=0.0):
    """Build one kit piece, tilt (rx) + quarter-turn (rz) it via at(), then place
    it by measured delta via s3d.transform (parent-axes, composition-safe)."""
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
    return s3d.assembly("ss_scene_deck3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_scene_deck3.glb")
