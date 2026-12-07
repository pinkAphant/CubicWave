"""fae_scene — Morgan's Fae Mushroom House glade, walkable.

Assembles the five fae pieces on the exact 3.0 m C12 lattice:
- Interior floor: the hexagon FLOWER — six `floor_tri_3m` decks fanned around the
  centre at z = 200 (apexes meeting at (0,0), bases on the hexagon sides) — the
  plan-view reading of "6 triangles put together", 6000 mm across corners.
- Stalk: one `c12_fae_stalk_crown` (six 3000x3000x3000 walls, peaks 2598.076).
- Collar: `c12_fae_collar` on the crown — six hip panels close the V-notches
  and the hex seat ring gives the cap a continuous seat (top at 1500*sqrt(3)).
- Cap: `c12_fae_cap` at z = 1500*sqrt(3) exactly, rim seated on the collar ring.
- Door: `c12_fae_door` against the +Y wall's outer face (threshold at ground).
- Windows: `c12_fae_window` on the 210 deg and 330 deg walls, outward-facing.
- Glade: nine `found_sq_3x3` meadow tiles (house centre left open), three flat
  stepping stones toward the door, and three inline toadstool props.

PLACEMENTS = (module_id, x_mm, y_mm, rz_deg, z_mm, rx_deg); put() lands a piece's
bbox centre on (x, y) and its floor on z.
"""
import importlib.util
import math
from pathlib import Path

import sand3d as s3d

PROGRAMS = Path(__file__).resolve().parents[2] / "sand3d" / "programs"

APOTHEM = 1500 * math.sqrt(3)    # hexagon side 3000 -> apothem 2598.076...
TRI_C = APOTHEM / 2              # 1299.038: flower-tri centre radius
OUTER = APOTHEM + 200            # wall outer face radius

MEADOW = [
    ("found_sq_3x3", -3000, -3000, 0, 0, 0),
    ("found_sq_3x3",      0, -3000, 0, 0, 0),
    ("found_sq_3x3",  3000, -3000, 0, 0, 0),
    ("found_sq_3x3", -3000,      0, 0, 0, 0),
    ("found_sq_3x3",  3000,      0, 0, 0, 0),
    ("found_sq_3x3", -3000,  3000, 0, 0, 0),
    ("found_sq_3x3",      0,  3000, 0, 0, 0),
    ("found_sq_3x3",  3000,  3000, 0, 0, 0),
    ("found_sq_3x3",      0,  6000, 0, 0, 0),
]

FLOWER_FLOOR = [
    # six deck triangles, apexes meeting at the centre, bases on the walls
    ("floor_tri_3m",  1125.0,  649.519, 120, 200, 0),
    ("floor_tri_3m",     0.0, 1299.038, 180, 200, 0),
    ("floor_tri_3m", -1125.0,  649.519, 240, 200, 0),
    ("floor_tri_3m", -1125.0, -649.519, 300, 200, 0),
    ("floor_tri_3m",     0.0, -1299.038,  0, 200, 0),
    ("floor_tri_3m",  1125.0, -649.519,  60, 200, 0),
]

HOUSE = [
    ("c12_fae_stalk_crown", 0, 0, 0, 0, 0),
    ("c12_fae_collar",      0, 0, 0, 0, 0),
    ("c12_fae_cap",         0, 0, 0, APOTHEM, 0),             # rim on the collar seat
    ("c12_fae_door",        0, OUTER + 100, 0, 0, 0),          # back face on the +Y wall
    ("c12_fae_window", -round((OUTER + 100) * math.cos(math.radians(30)), 3),
                        -round((OUTER + 100) * math.sin(math.radians(30)), 3), 120, 0, 0),
    ("c12_fae_window",  round((OUTER + 100) * math.cos(math.radians(30)), 3),
                        -round((OUTER + 100) * math.sin(math.radians(30)), 3), 240, 0, 0),
]

PLACEMENTS = MEADOW + FLOWER_FLOOR + HOUSE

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


def _toadstool(x, y, s=1.0):
    """Inline prop: cream stalk, red cone cap, one ceramic dot; floor at z=0."""
    stalk = s3d.cylinder("toadstool_stalk", 500 * s, 700 * s)
    s3d.material(stalk, "pine", color="#E8DCC0")
    cap = s3d.cone("toadstool_cap", 1100 * s, 400 * s)
    s3d.material(cap, "painted_metal", color="#C8323C")
    dot = s3d.sphere("toadstool_dot", 160 * s)
    s3d.material(dot, "ceramic", color="#F2EFE4")
    part = s3d.group("toadstool", s3d.at(stalk, z=0), s3d.at(cap, z=700 * s),
                     s3d.at(dot, x=0, y=-390 * s, z=790 * s))
    return s3d.transform(part, x=x, y=y)


def build():
    parts = [put(*p) for p in PLACEMENTS]
    parts.append(_toadstool(4600, 1600))
    parts.append(_toadstool(-4300, 2800))
    parts.append(_toadstool(2800, -4600, 0.8))
    for sy in (3900, 4900, 5900):                     # stepping stones toward the door
        stone = s3d.cylinder("stepping_stone", 700, 80)
        s3d.material(stone, "concrete", color="#9A9893")
        parts.append(s3d.transform(stone, x=0, y=sy))
    parts.append(put("fae_prop_snail_mailbox", 1900, 4550, 205, 0, 0))  # WO-FAE-004
    return s3d.assembly("fae_scene", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/fae_scene.glb")
