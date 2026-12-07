"""c12_stair_open_riser_timber_3x3: 3000x3000x3000 Rust/cabin open-riser twin-stringer stair.

Twin heavy 70x260 sloped pine stringers carrying 15 thick oak open treads
(200 rise x 200 going, 1100 wide) with clear sightlines underneath, bolted steel
gussets, and a rugged square walnut side rail.
"""
import math

import sand3d as s3d

PINE = ("pine", "#b88a54")
OAK = ("oak", "#9e7242")
STEEL = ("steel", "#7f8790")
WALNUT = ("walnut", "#5e3d24")

RISE, GOING, N = 200, 200, 15

# Open stringer band profile in (world y, world z), seated on the 20 mm floor pad.
STRINGER_YZ = [(-1500, 0), (1500, 2605), (1500, 2925), (1300, 2925), (-1500, 145)]


def _stringer(name):
    pts = [(-z, y) for (y, z) in STRINGER_YZ]
    return s3d.extrude(name, s3d.poly(pts), 70)


def _slope_base(zc, length, thick, deg):
    r = math.radians(deg)
    return zc - (length * math.sin(r) + thick * math.cos(r)) / 2


def build():
    parts = []

    # Pine floor pad gives the full 3000x3000 tile envelope.
    parts.append(s3d.material(
        s3d.at(s3d.box("floor_pad", 3000, 3000, 20), z=0), *PINE))

    # Twin heavy sloped pine stringers (70 thick, 260 deep).
    parts.append(s3d.material(
        s3d.at(_stringer("stringer_left"), ry=90, x=-620, y=0, z=20), *PINE))
    parts.append(s3d.material(
        s3d.at(_stringer("stringer_right"), ry=90, x=550, y=0, z=20), *PINE))

    # 15 open oak treads with bolted steel gussets at the stringers.
    for k in range(N):
        ty = -1400 + GOING * k
        top = RISE * (k + 1)
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tread_{k:02d}", 1100, GOING, 55), y=ty, z=top - 55), *OAK))
        for i, gx in enumerate((-542, 542)):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"gusset_{k:02d}_{i}", 12, 120, 120), x=gx, y=ty, z=top - 171),
                *STEEL))

    # Rugged square walnut side rail on the +X stringer.
    deg = math.degrees(math.atan2(2000, 2500))
    rail_len = math.hypot(2500, 2000)
    parts.append(s3d.material(
        s3d.at(s3d.box("side_rail", 60, rail_len, 80), x=600, y=-100,
               z=1900 - 80 * math.cos(math.radians(deg)) / 2, rx=deg), *WALNUT))
    for j, by in enumerate((-1200, -700, -200, 300, 800)):
        zt = by + 1655  # stringer top line (seated on the pad), embedded 10 mm
        zr = 900 + (by + 1350) * 2000 / 2500
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rail_post_{j}", 40, 40, zr - zt), x=595, y=by, z=zt), *WALNUT))

    return s3d.assembly("c12_stair_open_riser_timber_3x3", *parts)
