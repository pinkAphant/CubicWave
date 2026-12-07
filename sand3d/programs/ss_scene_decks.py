"""ss_scene_decks — TWO-DECK STACK: Deck 3 + Deck 4 connected by ladders.

Deck 3 (base, z=0) is the full crew-quarters deck (see ss_scene_deck3.py).
Deck 4 (z=+3000, one 3000 mm module up) is a lighter outfit: the same corridor
ring + courtyard skylight, four ceiling fixtures, a few props, and roof solar.
The courtyard of both decks is an open 3 x 3 shaft, so TWO ss_ladder pieces
(3000 mm tall, exact module height) stand in the shaft connecting the decks —
climb z 0 -> 3000 and step onto Deck 4's walkway.

Exported by sand3d/build_scene.py. PLACEMENTS = single source of truth:
(module_id, x_mm, y_mm, rz_deg, z_mm, rx_deg) at tile centres (3000*i, 3000*j).
"""
import importlib.util
from pathlib import Path

import sand3d as s3d

PROGRAMS = Path(__file__).resolve().parents[2] / "sand3d" / "programs"
T = 3000  # tile pitch, mm
H = 3000  # deck-to-deck rise, mm (one ladder exactly)

D3 = [
    # -- deck 3: corridor ring (3x3 perimeter) --------------------------------
    ("ss_corridor_l",      0 * T, 0 * T, -90, 0, 0),
    ("ss_corridor_window", 1 * T, 0 * T,   0, 0, 0),
    ("ss_corridor_l",      2 * T, 0 * T,   0, 0, 0),
    ("ss_corridor_door",   2 * T, 1 * T, -90, 0, 0),
    ("ss_corridor_l",      2 * T, 2 * T,  90, 0, 0),
    ("ss_corridor_door",   1 * T, 2 * T,   0, 0, 0),
    ("ss_corridor_l",      0 * T, 2 * T, 180, 0, 0),
    ("ss_corridor_door",   0 * T, 1 * T,  90, 0, 0),
    # -- wings ---------------------------------------------------------------
    ("ss_corridor_end",    3 * T, 1 * T,   0, 0, 0),
    ("ss_hatch_airlock",   3 * T - 900, 1 * T, 90, 0, 0),
    ("ss_room_open",       1 * T, 3 * T,  90, 0, 0),
    ("ss_room_cell_door",  1 * T, 4 * T, -90, 0, 0),
    ("ss_room_open",      -1 * T, 1 * T,   0, 0, 0),
    ("ss_room_cell_door", -2 * T, 1 * T,   0, 0, 0),
    ("ss_room_open",       1 * T, -1 * T, 90, 0, 0),
    ("ss_room_cell_door",  1 * T, -2 * T, 90, 0, 0),
    # -- mess room -------------------------------------------------------------
    ("ss_table_mess",      3000,  9000, 0, 0, 0),
    ("ss_bench",           2100,  9000, 90, 0, 0),
    ("ss_bench",           3900,  9000, 90, 0, 0),
    ("ss_console_holo",    3000,  9900, 0, 0, 0),
    ("ss_chair",           3650,  8450, 180, 0, 0),
    ("ss_stool",           2400,  8450, 0, 0, 0),
    ("ss_plant_hydro",     1850, 10150, 0, 0, 0),
    ("ss_light_fixture",   3000,  9000, 0, 2800, 0),
    # -- bunk room ---------------------------------------------------------------
    ("ss_bed_bunk_lower",  3000, 11250, 90, 0, 0),
    ("ss_bed_bunk_lower",  3000, 12500, 90, 0, 0),
    ("ss_locker",          3000, 13050, 0, 0, 0),
    ("ss_light_fixture",   3000, 12000, 0, 2800, 0),
    # -- med bay ---------------------------------------------------------------
    ("ss_bed_medic",      -3000,  3000, 0, 0, 0),
    ("ss_console_bedside",-1900,  2100, 0, 0, 0),
    ("ss_monitor_panel",  -1900,  4260, 180, 0, 0),
    ("ss_light_fixture",  -3000,  3000, 0, 2800, 0),
    # -- cargo bay ---------------------------------------------------------------
    ("ss_rack_cargo",      2000, -3000, 90, 0, 0),
    ("ss_rack_food",       3700, -3000, 0, 0, 0),
    ("ss_crate_small",     2400, -2100, 0, 0, 0),
    ("ss_crate_small",     3900, -2100, 0, 0, 0),
    ("ss_canister_fuel",   3000, -3900, 0, 0, 0),
    ("ss_tank_oxygen",     3900, -3900, 0, 0, 0),
    ("ss_ladder",          4250, -3000, 90, 0, 0),
    ("ss_light_fixture",   3000, -3000, 0, 2800, 0),
    # -- vestibule ---------------------------------------------------------------
    ("ss_crate_small",     8600,  2200, 0, 0, 0),
    ("ss_light_fixture",   9000,  3000, 0, 2800, 0),
    # -- ring lights + roofs + courtyard garden --------------------------------
    ("ss_light_fixture",   3000,     0, 0, 2800, 0),
    ("ss_light_fixture",   6000,  6000, 0, 2800, 0),
    ("ss_light_fixture",      0,  6000, 0, 2800, 0),
    ("ss_solar_panel",     3000, 12000, 0, 3000, 90),
    ("ss_solar_panel",     3000, -6000, 0, 3000, 90),
    ("ss_solar_panel",    -6000,  3000, 0, 3000, 90),
    ("ss_solar_panel",     3000,  3000, 0,    0, 90),
    ("ss_plant_hydro",     2400,  2500, 0,  100, 0),
    ("ss_stool",           3600,  2600, 0,  100, 0),
    ("ss_bench",           3000,  3400, 0,  100, 0),
]

# -- deck 4: same ring + courtyard skylight, light outfit, one module up -----
D4 = [
    ("ss_corridor_l",      0 * T, 0 * T, -90, H, 0),
    ("ss_corridor_window", 1 * T, 0 * T,   0, H, 0),
    ("ss_corridor_l",      2 * T, 0 * T,   0, H, 0),
    ("ss_corridor_door",   2 * T, 1 * T, -90, H, 0),
    ("ss_corridor_l",      2 * T, 2 * T,  90, H, 0),
    ("ss_corridor_door",   1 * T, 2 * T,   0, H, 0),
    ("ss_corridor_l",      0 * T, 2 * T, 180, H, 0),
    ("ss_corridor_door",   0 * T, 1 * T,  90, H, 0),
    ("ss_light_fixture",   3000,     0, 0, H + 2800, 0),
    ("ss_light_fixture",   6000,  6000, 0, H + 2800, 0),
    ("ss_light_fixture",      0,  6000, 0, H + 2800, 0),
    ("ss_light_fixture",   6000,  3000, 0, H + 2800, 0),
    ("ss_crate_small",     2400,  2400, 0, H, 0),
    ("ss_crate_small",     3600,  2400, 0, H, 0),
    ("ss_plant_hydro",     3600,  3600, 0, H, 0),
    ("ss_solar_panel",     3000, 12000, 0, H + 3000, 90),
    ("ss_solar_panel",     3000, -6000, 0, H + 3000, 90),
]

# -- the connection: two ladders up the open courtyard shaft ------------------
LADDER_LINK = [
    ("ss_ladder",          2700,  3000, 0, 0, 0),
    ("ss_ladder",          3300,  3000, 0, 0, 0),
]

PLACEMENTS = D3 + D4 + LADDER_LINK

_CACHE = {}


def _module(mod_id):
    if mod_id not in _CACHE:
        spec = importlib.util.spec_from_file_location(mod_id, PROGRAMS / f"{mod_id}.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        _CACHE[mod_id] = m
    return _CACHE[mod_id]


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
    return s3d.assembly("ss_scene_decks", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_scene_decks.glb")
