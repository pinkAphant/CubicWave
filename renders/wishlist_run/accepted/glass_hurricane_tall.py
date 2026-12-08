"""Curved hurricane glass cocktail with punch, straw, and orange slice."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
PUNCH = ("water", "#ff5868")
STRAW = ("plastic", "#34e860")
ORANGE = ("glossy_plastic", "#f59e0b")


def build():
    with s3d.facets(12):
        foot = s3d.at(s3d.cone("hurricane_foot", 86, 12, d2=24), z=0)
        stem = s3d.at(s3d.cylinder("hurricane_stem", 16, 100), z=12)
        bowl = s3d.at(s3d.cone("hurricane_bowl", 24, 112, d2=86), z=112)
        liquid = s3d.at(s3d.cone("punch_liquid", 22, 76, d2=72), z=116)
        straw = s3d.at(s3d.cylinder("green_straw", 10, 120), x=18, y=8, z=104)
        orange = s3d.at(s3d.cylinder("orange_slice", 42, 10), x=-22, y=-10, z=214, ry=90)
    return s3d.assembly(
        "glass_hurricane_tall",
        s3d.material(foot, *GLASS),
        s3d.material(stem, *GLASS),
        s3d.material(bowl, *GLASS),
        s3d.material(liquid, *PUNCH),
        s3d.material(straw, *STRAW),
        s3d.material(orange, *ORANGE),
    )
