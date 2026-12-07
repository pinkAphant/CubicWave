"""Poolside watermelon-wedge sun lounger with oak slatted frame, crimson seed-inlaid fabric cushion, and rind-green bolster headrest."""
import sand3d as s3d

OAK = ("oak", "#9A6B3F")
FLESH_RED = ("fabric", "#E83B4E")
RIND_DARK = ("fabric", "#1F5E2E")
SEED_DARK = ("leather", "#231B18")


def build():
    parts = []
    for i, (lx, ly) in enumerate([(-340, -840), (340, -840), (-340, 740), (340, 740)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"lounger_leg_{i}", 60, 60, 260), *OAK), x=lx, y=ly, z=0))

    rail_l = s3d.at(s3d.material(s3d.box("side_rail_left", 60, 1760, 60), *OAK), x=-340, y=-50, z=260)
    rail_r = s3d.at(s3d.material(s3d.box("side_rail_right", 60, 1760, 60), *OAK), x=340, y=-50, z=260)
    parts.extend([rail_l, rail_r])

    for i in range(12):
        sy = -850 + i * 145
        parts.append(s3d.at(s3d.material(s3d.box(f"deck_slat_{i}", 620, 60, 24), *OAK), x=0, y=sy, z=296))

    seat_cushion = s3d.at(s3d.material(s3d.box("seat_cushion", 660, 1220, 70), *FLESH_RED), x=0, y=-280, z=320)
    back_cushion = s3d.at(s3d.material(s3d.box("back_cushion", 648, 560, 70), *FLESH_RED), x=0, y=540, z=430, rx=-28)
    parts.extend([seat_cushion, back_cushion])

    for i, (sx, sy) in enumerate([(-140, -560), (140, -520), (-80, -240), (120, -200), (-150, 80), (110, 120)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"cushion_seed_{i}", 26, 44, 14), *SEED_DARK), x=sx, y=sy, z=390))

    with s3d.facets(12):
        bolster = s3d.at(s3d.material(s3d.cylinder("rind_headrest_bolster", 130, 560), *RIND_DARK), x=-280, y=680, z=490, ry=90)
        parts.append(bolster)

    return s3d.assembly("wml_beach_lounger", *parts)
