"""c12_stair_int_straight_3x6: 3000x6000x3000 straight residential interior staircase.

15 oak treads (200 rise x 280 going, 4200 run) along the -X edge over full-height
birch closed-riser blocks, 900 bottom approach pad and 900 top landing, walnut
handrail with square birch balusters.
"""
import math

import sand3d as s3d

OAK = ("oak", "#bc8d56")
BIRCH = ("birch", "#f3f0e8")
WALNUT = ("walnut", "#5f3d24")

RISE, GOING, N = 200, 280, 15
FX = -950  # flight center x (run along -X edge)
Y0 = -2100


def build():
    parts = []

    parts.append(s3d.material(
        s3d.at(s3d.box("approach_pad", 3000, 900, 100), y=-2550, z=0), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("top_landing", 3000, 900, 200), y=2550, z=2800), *BIRCH))

    # Full-height birch riser blocks with oak tread caps.
    for k in range(N):
        front = Y0 + GOING * k
        top = RISE * (k + 1)
        parts.append(s3d.material(
            s3d.at(s3d.box(f"riser_block_{k:02d}", 1092, GOING, top - 60),
                   x=FX, y=front + 140, z=0), *BIRCH))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tread_{k:02d}", 1100, GOING, 60), x=FX, y=front + 140, z=top - 60),
            *OAK))

    # Walnut handrail on the inner (+X) edge of the flight.
    rail_len = math.hypot(3200, 2200)
    deg = math.degrees(math.atan2(2200, 3200))
    parts.append(s3d.material(
        s3d.at(s3d.box("handrail", 60, rail_len, 45), x=-435, y=-350,
               z=1850 - 45 * math.cos(math.radians(deg)) / 2, rx=deg), *WALNUT))

    # Square birch balusters from tread tops into the handrail.
    for i, by in enumerate((-1800, -1400, -1000, -600, -200, 200, 600, 1000, 1200)):
        zt = RISE * math.ceil((by - Y0) / GOING)
        zr = 750 + (by + 1950) * 2200 / 3200
        parts.append(s3d.material(
            s3d.at(s3d.box(f"baluster_{i}", 35, 35, zr - zt), x=-435, y=by, z=zt), *BIRCH))

    return s3d.assembly("c12_stair_int_straight_3x6", *parts)
