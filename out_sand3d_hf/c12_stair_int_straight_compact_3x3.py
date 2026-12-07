"""c12_stair_int_straight_compact_3x3: 3000x3000x3000 compact single-cell straight stair.

15 solid oak treads (200 rise x 200 going spanning y=-1500..+1500) along the -X side,
closed birch side stringers on a birch floor pad, birch wall panel, and a sloped
walnut wall handrail on brackets.
"""
import math

import sand3d as s3d

OAK = ("oak", "#bc8d56")
BIRCH = ("birch", "#f2efe8")
WALNUT = ("walnut", "#613e25")

RISE, GOING, N = 200, 200, 15

# Closed stringer side profile in (world y, world z), seated on the 20 mm floor pad.
STRINGER_YZ = [(-1500, 0), (1500, 2660), (1500, 2970), (-1500, 300)]


def _stringer(name):
    # Draw in profile coords (u = -world_z, v = world_y); ry=90 maps u -> +Z, v -> +Y.
    pts = [(-z, y) for (y, z) in STRINGER_YZ]
    return s3d.extrude(name, s3d.poly(pts), 60)


def build():
    parts = []

    # Floor pad and -X wall panel give the full 3000x3000 tile envelope.
    parts.append(s3d.material(
        s3d.at(s3d.box("floor_pad", 3000, 3000, 20), z=0), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("wall_panel", 60, 2960, 2980), x=-1470, y=0, z=20), *BIRCH))

    # Closed birch side stringers flanking the 1050 mm flight (x -1440..-330).
    parts.append(s3d.material(
        s3d.at(_stringer("stringer_wall"), ry=90, x=-1440, y=0, z=20), *BIRCH))
    parts.append(s3d.material(
        s3d.at(_stringer("stringer_open"), ry=90, x=-330, y=0, z=20), *BIRCH))

    # 15 solid oak treads (x -1380..-330 between the stringers).
    for k in range(N):
        ty = -1400 + GOING * k
        top = RISE * (k + 1)
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tread_{k:02d}", 1050, GOING, 50), x=-855, y=ty, z=top - 50), *OAK))

    # Sloped walnut wall handrail on brackets against the wall face.
    deg = 45
    rail_len = math.hypot(1700, 1700)
    parts.append(s3d.material(
        s3d.at(s3d.box("wall_handrail", 60, rail_len, 50), x=-1405, y=-550,
               z=2000 - 50 * math.cos(math.radians(deg)) / 2, rx=deg), *WALNUT))
    for i, by in enumerate((-1250, -850, -450, -50, 250)):
        zr = 1150 + (by + 1400)  # handrail centerline height at this y
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rail_bracket_{i}", 40, 30, 120), x=-1425, y=by, z=zr - 120), *WALNUT))

    return s3d.assembly("c12_stair_int_straight_compact_3x3", *parts)
