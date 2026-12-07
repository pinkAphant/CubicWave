"""c12_stair_int_carpet_runner_3x6: 3000x6000x3000 carpeted straight rambler stair.

15 oak treads (200 rise x 280 going) over full-height birch closed-riser blocks,
with a centered 760 mm oatmeal fabric runner wrap, brass runner rods in the riser
creases, birch trim and a walnut handrail with birch balusters.
"""
import math

import sand3d as s3d

OAK = ("oak", "#b88852")
FABRIC = ("fabric", "#cfc4b0")
BRASS = ("brass", "#c9a24b")
BIRCH = ("birch", "#f4f1ea")
WALNUT = ("walnut", "#5e3c24")

RISE, GOING, N = 200, 280, 15
Y0 = -2100  # front of first tread


def build():
    parts = []

    # Bottom approach pad and top landing (full 3000 mm width).
    parts.append(s3d.material(
        s3d.at(s3d.box("approach_pad", 3000, 900, 100), y=-2550, z=0), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("top_landing", 3000, 900, 200), y=2550, z=2800), *BIRCH))

    # Full-height birch riser blocks + oak tread caps + runner wrap + brass rods.
    with s3d.facets(8):
        for k in range(N):
            front = Y0 + GOING * k
            top = RISE * (k + 1)
            parts.append(s3d.material(
                s3d.at(s3d.box(f"riser_block_{k:02d}", 1092, GOING, top - 60),
                       y=front + 140, z=0), *BIRCH))
            parts.append(s3d.material(
                s3d.at(s3d.box(f"tread_{k:02d}", 1100, GOING, 60), y=front + 140, z=top - 60),
                *OAK))
            if k < N - 1:
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"runner_tread_{k:02d}", 760, GOING, 12),
                           y=front + 140, z=top), *FABRIC))
            parts.append(s3d.material(
                s3d.at(s3d.box(f"runner_riser_{k:02d}", 760, 12, 172 if k < N - 1 else 156),
                       y=front - 2, z=RISE * k + 40), *FABRIC))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"runner_rod_{k:02d}", 22, 800),
                       y=front + 30, z=RISE * k + 151, ry=90), *BRASS))

    # Walnut handrail on the +X edge, paralleling the flight.
    rail_len = math.hypot(3200, 2200)
    deg = math.degrees(math.atan2(2200, 3200))
    parts.append(s3d.material(
        s3d.at(s3d.box("handrail", 70, rail_len, 45), x=505, y=-350,
               z=1850 - 45 * math.cos(math.radians(deg)) / 2, rx=deg), *WALNUT))

    # Birch balusters from tread tops into the handrail.
    for i, by in enumerate((-1800, -1000, -200, 600, 1200)):
        zt = RISE * math.ceil((by - Y0) / GOING)
        zr = 750 + (by + 1950) * 2200 / 3200
        parts.append(s3d.material(
            s3d.at(s3d.box(f"baluster_{i}", 40, 40, zr - zt), x=505, y=by, z=zt), *BIRCH))

    return s3d.assembly("c12_stair_int_carpet_runner_3x6", *parts)
