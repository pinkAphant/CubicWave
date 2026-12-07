"""c12_stair_int_split_half_3x3: 3000x3000x1500 American split-level half-flight stair.

10 oak treads (150 rise x 240 going, 2400 run + 600 top landing) over full-height
birch closed-riser blocks, birch side floor pads, and an open side balustrade with
chunky walnut newel posts.
"""
import math

import sand3d as s3d

OAK = ("oak", "#be8f58")
BIRCH = ("birch", "#f3f0e8")
WALNUT = ("walnut", "#5e3c24")

RISE, GOING, N = 150, 240, 10


def build():
    parts = []

    # Birch side floor pads flanking the flight (full 3000 mm tile width).
    for i, px in enumerate((-1050, 1050)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"side_pad_{i}", 900, 3000, 40), x=px, z=0), *BIRCH))

    # Full-height birch riser blocks with oak tread caps.
    for k in range(N):
        front = -1500 + GOING * k
        top = RISE * (k + 1)
        parts.append(s3d.material(
            s3d.at(s3d.box(f"riser_block_{k:02d}", 1200, GOING, top - 50),
                   y=front + 120, z=0), *BIRCH))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tread_{k:02d}", 1200, GOING, 50), y=front + 120, z=top - 50), *OAK))

    # Top landing slab (y 900..1500, top z=1500).
    parts.append(s3d.material(
        s3d.at(s3d.box("top_landing", 1200, 600, 50), y=1200, z=1450), *OAK))

    # Chunky walnut newel posts flanking the flight on the pads.
    for i, px in enumerate((-645, 645)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"newel_low_{i}", 90, 90, 780), x=px, y=-1400, z=40), *WALNUT))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"newel_high_{i}", 90, 90, 1400), x=px, y=820, z=40), *WALNUT))

    # Sloped walnut handrails between newel tops, with birch balusters.
    deg = math.degrees(math.atan2(620, 2220))
    rail_len = math.hypot(2220, 620)
    for i, px in enumerate((-645, 645)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"handrail_{i}", 60, rail_len, 45), x=px, y=-290,
                   z=1130 - 45 * math.cos(math.radians(deg)) / 2, rx=deg), *WALNUT))
        for j, by in enumerate((-1150, -800, -450, -100, 250, 600)):
            zr = 820 + (by + 1400) * 620 / 2220
            parts.append(s3d.material(
                s3d.at(s3d.box(f"baluster_{i}_{j}", 30, 30, zr - 40), x=px, y=by, z=40), *BIRCH))

    return s3d.assembly("c12_stair_int_split_half_3x3", *parts)
