"""c12_stair_landing_ext_steel_3x3: 3000x3000x4050 industrial galvanized steel stair landing tower.

Four 120x120 angle corner legs with X-bracing on two flanks, diamond-ribbed steel
deck at z=2860..3000, and 1050 mm tubular guardrails on three sides (open +Y stair entry).
"""
import math

import sand3d as s3d

STEEL = ("steel", "#7f8790")
DECK = ("steel", "#6c737b")

LEG = 1440
DECK_Z = 2860


def build():
    parts = []

    # Four corner angle legs.
    for i, (lx, ly) in enumerate(((-LEG, -LEG), (LEG, -LEG), (-LEG, LEG), (LEG, LEG))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"leg_{i}", 120, 120, DECK_Z), x=lx, y=ly, z=0), *STEEL))

    # X-bracing on the two flanks (+X / -X sides).
    deg = math.degrees(math.atan2(DECK_Z, 2 * LEG))
    brace_len = math.hypot(2 * LEG, DECK_Z)
    for i, sx in enumerate((-LEG, LEG)):
        for j, sgn in enumerate((1, -1)):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"xbrace_{i}_{j}", 60, brace_len, 60), x=sx + (8 if j else -8),
                       y=0, z=DECK_Z / 2, rx=sgn * deg), *STEEL))

    # Head beams on the legs and the diamond-ribbed walking deck at z=2860..3000.
    for i, by in enumerate((-LEG, LEG)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"head_beam_{i}", 2880, 100, 60), y=by, z=DECK_Z), *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("deck_plate", 3000, 3000, 80), z=DECK_Z + 60), *DECK))
    for i, (ry_, ang, z0) in enumerate(((-700, 45, 3000), (0, -45, 3006), (700, 45, 3000))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"deck_rib_{i}", 1800, 40, 14), y=ry_, z=z0, rz=ang), *DECK))

    # Tubular guardrails on three sides (open +Y).
    with s3d.facets(10):
        posts = [(-LEG, -LEG), (0, -LEG), (LEG, -LEG), (-LEG, 0), (LEG, 0), (-LEG, LEG), (LEG, LEG)]
        for i, (px, py) in enumerate(posts):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rail_post_{i}", 48, 1030), x=px, y=py, z=3000), *STEEL))
        for i, zr in enumerate((3500, 4026)):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rail_back_{i}", 48, 2880), x=-LEG, y=-LEG + 6, z=zr, ry=90),
                *STEEL))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rail_west_{i}", 48, 2880), x=-LEG + 6, y=-LEG, z=zr, rx=-90),
                *STEEL))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rail_east_{i}", 48, 2880), x=LEG - 6, y=-LEG, z=zr, rx=-90),
                *STEEL))

    return s3d.assembly("c12_stair_landing_ext_steel_3x3", *parts)
