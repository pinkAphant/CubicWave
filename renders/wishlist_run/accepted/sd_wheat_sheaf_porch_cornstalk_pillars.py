"""Porch cornstalk bundle in oak planter with seven stalks, ears, and bow."""
import sand3d as s3d

OAK = ("oak", "#6B472B")
PINE = ("pine", "#C9A858")
LEAF = ("leaf", "#B89246")
GOLD = ("plastic", "#D89E24")
BOW = ("fabric", "#C45224")

WIDTH = 480
DEPTH = 480
HEIGHT = 1850


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("weighted_oak_planter", 480, 320), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("planter_rim", 480, 24), *OAK), z=308))
    parts.append(s3d.at(s3d.material(s3d.box("planter_cross_band", 480, 480, 24), *OAK), z=150))

    stalk_specs = [
        (-120, -80, 1530, -4),
        (0, -120, 1650, 3),
        (120, -60, 1580, 5),
        (-100, 80, 1700, -5),
        (20, 100, 1780, 2),
        (130, 90, 1620, 6),
        (0, 0, 1850, 0),
    ]
    for i, (sx, sy, sh, tilt) in enumerate(stalk_specs):
        stalk = s3d.material(s3d.box(f"corn_stalk_{i}", 24, 24, sh), *PINE)
        parts.append(s3d.at(stalk, x=sx, y=sy, z=320, ry=tilt))

    with s3d.facets(6):
        for i, (sx, sy, sh, tilt) in enumerate(stalk_specs[:4]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"golden_corn_ear_{i}", 56, 180), *GOLD), x=sx + 24, y=sy, z=320 + sh - 260, ry=tilt))

    for i, (sx, sy, sh, tilt) in enumerate(stalk_specs):
        blade = s3d.material(s3d.box(f"corn_blade_{i}", 120, 16, 240), *LEAF)
        parts.append(s3d.at(blade, x=sx + 40, y=sy, z=320 + sh // 2, ry=25 + tilt))

    parts.append(s3d.at(s3d.material(s3d.box("porch_bow_knot", 48, 48, 48), *BOW), z=1050))
    parts.append(s3d.at(s3d.material(s3d.box("porch_bow_left", 110, 24, 60), *BOW), x=-70, z=1044))
    parts.append(s3d.at(s3d.material(s3d.box("porch_bow_right", 110, 24, 60), *BOW), x=70, z=1044))

    return s3d.assembly("sd_wheat_sheaf_porch_cornstalk_pillars", *parts)
