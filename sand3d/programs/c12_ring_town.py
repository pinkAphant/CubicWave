"""c12_ring_town — Hexagonal market town on the proven C12 lattice.

Kolmogorov aesthetic per LoRAs/round1/world (market-town + city-street):
blunt faceted buildings, flat clear light, dense surface skins, zero fog.

Plan (all mm, all angles multiples of 30 deg):
- Centre: the WO-001-proven hexagon flower (six floor_tri_3m) with Morgan's
  mushroom house as the town hall, door opening onto the north-east street.
- Six radial streets at phi = 30 + 60k degrees, two 6x6 road tiles each,
  inner edge exactly on the hexagon apothem (1500*sqrt(3) = 2598.076211).
- Six themed houses at corner angles a = 60b, radius 10500, each rotated
  (theta = a + 270) so its door wall faces the plaza. Squares keep yaw
  multiples of 30 deg: fully C12-legal.
- Six umbrella pines at radius 7000 on corner angles (clear of the 6 m
  road halfwidth), six deco streetlamps flanking the street mouths.

PLACEMENTS = (module_id, x_mm, y_mm, rz_deg, z_mm, rx_deg); put() lands a
piece's bbox centre on (x, y) and its floor on z.
"""
import importlib.util
import math
from pathlib import Path

import sand3d as s3d

PROGRAMS = Path(__file__).resolve().parents[2] / "sand3d" / "programs"

APOTHEM = 1500 * math.sqrt(3)      # 2598.076211: hexagon side-midpoint radius
OUTER = APOTHEM + 200              # mushroom wall outer face
HOUSE_R = 10500.0
TREE_R = 7000.0

FLOWER_FLOOR = [
    ("floor_tri_3m",  1125.0,  649.519, 120, 200, 0),
    ("floor_tri_3m",     0.0, 1299.038, 180, 200, 0),
    ("floor_tri_3m", -1125.0,  649.519, 240, 200, 0),
    ("floor_tri_3m", -1125.0, -649.519, 300, 200, 0),
    ("floor_tri_3m",     0.0, -1299.038,  0, 200, 0),
    ("floor_tri_3m",  1125.0, -649.519,  60, 200, 0),
]

TOWN_HALL = [
    ("c12_fae_stalk_crown", 0, 0, 0, 0, 0),
    ("c12_fae_collar",      0, 0, 0, 0, 0),
    ("c12_fae_cap",         0, 0, 0, APOTHEM, 0),
    ("c12_fae_door",        0, OUTER + 100, 0, 0, 0),
    ("c12_fae_window", -round((OUTER + 100) * math.cos(math.radians(30)), 3),
                        -round((OUTER + 100) * math.sin(math.radians(30)), 3), 120, 0, 0),
    ("c12_fae_window",  round((OUTER + 100) * math.cos(math.radians(30)), 3),
                        -round((OUTER + 100) * math.sin(math.radians(30)), 3), 240, 0, 0),
]

# (north, east, west skins; south is always the plaza-facing door wall)
THEMES = [
    ("shrine",    "wall_shrine_lacquer",    "wall_shoji_lattice",     "wall_obsidian_steel",
     "wall_shoji_sliding_door", "wall_shinobi_balcony",  "roof_gable_3x3"),
    ("azure",     "wall_curtain_azure",     "wall_brutalist_ribbed",  "wall_tower_pilaster",
     "wall_marquee_lobby",      "wall_tower_ribbon_win", "roof_flat_3x3"),
    ("clubhouse", "wall_clubhouse_plank_3x3", "wall_clubhouse_shutter_3x3", "wall_clubhouse_plank_3x3",
     "wall_clubhouse_door_3x3", "wall_clubhouse_plank_3x3", "roof_gable_3x3"),
    ("diner",     "wall_diner_chrome",      "wall_alley_service",     "wall_civic_brick_red",
     "wall_shopfront_open",     "wall_diner_chrome",     "roof_flat_3x3"),
    ("garage",    "wall_corrugated_steel",  "wall_gas_station_bay",   "wall_corrugated_steel",
     "wall_garage_rollup",      "wall_corrugated_steel", "roof_flat_3x3"),
    ("civic",     "wall_civic_brick_red",   "wall_civic_brick_red",   "wall_civic_brick_red",
     "wall_shopfront_open",     "wall_civic_brick_red",  "roof_gable_3x3"),
]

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


def polar(r, deg):
    a = math.radians(deg)
    return r * math.cos(a), r * math.sin(a)


def rot(x, y, deg):
    a = math.radians(deg)
    return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)


def streets():
    out = []
    for k in range(6):
        phi = 30 + 60 * k
        rz = phi - 90
        for j in range(2):
            x, y = polar(APOTHEM + 3000 + 6000 * j, phi)
            out.append(("road_straight_6x6", x, y, rz, 0, 0))
        # lamp flanking the street mouth, alternating sides
        side = 1 if k % 2 else -1
        lx, ly = polar(5600, phi)
        px, py = polar(side * 3400, phi + 90)
        out.append(("vice_streetlamp_deco", lx + px, ly + py, phi, 150, 0))
    return out


def house(b):
    name, north, east, west, door, upper, roof = THEMES[b]
    a = 60 * b
    theta = a + 270                    # local -Y (door wall) faces the plaza
    cx, cy = polar(HOUSE_R, a)
    out = [("found_sq_3x3", cx, cy, theta, 0, 0)]

    def wall(skin, lx, ly, lrz, z):
        wx, wy = rot(lx, ly, theta)
        out.append((skin, cx + wx, cy + wy, lrz + theta, z, 0))

    for z, skins in ((200, (north, east, west, door)), (3400, (upper,) * 4)):
        n, e, w, s = skins
        wall(n, 0, 1500, 180, z)
        wall(e, 1500, 0, 90, z)
        wall(w, -1500, 0, -90, z)
        wall(s, 0, -1500, 0, z)
        if z == 200:
            out.append(("floor_sq_3x3", cx, cy, theta, 3200, 0))
    out.append((roof, cx, cy, theta, 6400, 0))
    return out


def build():
    parts = [put(*p) for p in FLOWER_FLOOR + TOWN_HALL]
    parts += [put(*p) for p in streets()]
    for b in range(6):
        parts += [put(*p) for p in house(b)]
        tx, ty = polar(TREE_R, 60 * b)
        parts.append(put("tree_pine_umbrella_3x3", tx, ty, 30 * b, 0, 0))
    return s3d.assembly("c12_ring_town", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_ring_town.glb")
