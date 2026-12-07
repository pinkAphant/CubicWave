"""c12_stair_l_turn_timber_r_3x3: 3000x3000x3000 residential right-turn mirror L-staircase.

5 oak treads (200 rise, 1000 wide) climbing -X to a 1000x1000 corner landing at
z=1000, turning 90 deg right for 10 oak treads climbing +Y to z=3000; birch closed
riser blocks and skirt boards, walnut inner balustrade.
"""
import math

import sand3d as s3d

OAK = ("oak", "#be8f58")
BIRCH = ("birch", "#f3f0e8")
WALNUT = ("walnut", "#5e3c24")

RISE = 200


def build():
    parts = []

    # Approach pad at the foot of the lower flight.
    parts.append(s3d.material(
        s3d.at(s3d.box("approach_pad", 1004, 1000, 20), x=998, y=-1000, z=0), *BIRCH))

    # Lower flight: 5 treads climbing -X (y -1500..-500) on full-height riser blocks.
    for k in range(5):
        front = 500 - 200 * k
        top = RISE * (k + 1)
        parts.append(s3d.material(
            s3d.at(s3d.box(f"riser_block_low_{k}", 200, 1000, top - 50),
                   x=front - 100, y=-1000, z=0), *BIRCH))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tread_low_{k}", 200, 1000, 50), x=front - 100, y=-1000, z=top - 50),
            *OAK))

    # Corner landing at z=1000 on a full-height birch apron block.
    parts.append(s3d.material(
        s3d.at(s3d.box("landing_apron", 992, 1000, 950), x=-1000, y=-996, z=0), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("corner_landing", 1000, 1000, 50), x=-1000, y=-1000, z=950), *OAK))

    # Upper flight: 10 treads climbing +Y (x -1500..-500) to z=3000.
    for k in range(10):
        front = -500 + 200 * k
        top = 1000 + RISE * (k + 1)
        parts.append(s3d.material(
            s3d.at(s3d.box(f"riser_block_up_{k:02d}", 1000, 200, top - 50),
                   x=-1000, y=front + 100, z=0), *BIRCH))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tread_up_{k:02d}", 1000, 200, 50), x=-1000, y=front + 100, z=top - 50),
            *OAK))

    # Birch skirt boards on the outer edges.
    parts.append(s3d.material(
        s3d.at(s3d.box("skirt_low", 1100, 30, 260), x=0, y=-1479,
               z=650 - 260 * math.cos(math.radians(45)) / 2, ry=45), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("skirt_up", 30, 2200, 260), x=-1479, y=450,
               z=2100 - 260 * math.cos(math.radians(45)) / 2, rx=45), *BIRCH))

    # Walnut inner newel at the landing corner.
    parts.append(s3d.material(
        s3d.at(s3d.box("newel_corner", 90, 90, 700), x=-545, y=-545, z=1000), *WALNUT))

    # Inner walnut handrails.
    deg_l = math.degrees(math.atan2(1000, 960))
    len_l = math.hypot(960, 1000)
    parts.append(s3d.material(
        s3d.at(s3d.box("handrail_low", len_l, 60, 45), x=0, y=-535,
               z=1200 - 45 * math.cos(math.radians(deg_l)) / 2, ry=deg_l), *WALNUT))
    deg_u = math.degrees(math.atan2(1050, 1700))
    len_u = math.hypot(1700, 1050)
    parts.append(s3d.material(
        s3d.at(s3d.box("handrail_up", 60, len_u, 45), x=-545, y=450,
               z=2375 - 45 * math.cos(math.radians(deg_u)) / 2, rx=deg_u), *WALNUT))

    # Birch balusters from tread tops into the inner handrails.
    for j, bx in enumerate((-360, -120, 120, 360)):
        zt = RISE * math.ceil((500 - bx) / 200)
        zr = 700 + (480 - bx) * 1000 / 960
        parts.append(s3d.material(
            s3d.at(s3d.box(f"bal_low_{j}", 30, 30, zr - zt), x=bx, y=-535, z=zt), *BIRCH))
    for j, by in enumerate((-320, 80, 480, 880, 1280)):
        zt = 1000 + RISE * math.ceil((by + 500) / 200)
        zr = 1850 + (by + 400) * 1050 / 1700
        parts.append(s3d.material(
            s3d.at(s3d.box(f"bal_up_{j}", 30, 30, zr - zt), x=-545, y=by, z=zt), *BIRCH))

    return s3d.assembly("c12_stair_l_turn_timber_r_3x3", *parts)
