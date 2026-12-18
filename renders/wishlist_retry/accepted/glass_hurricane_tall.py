"""Curved hurricane glass cocktail with punch, straw, and orange slice."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
PUNCH = ("water", "#ff5868")
STRAW = ("plastic", "#34e860")
ORANGE = ("glossy_plastic", "#f5a623")


def build():
    with s3d.facets(12):
        foot = s3d.at(s3d.material(s3d.cylinder("hurricane_foot", 86, 10), *GLASS), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("hurricane_stem", 14, 110), *GLASS), z=10)
        bowl = s3d.at(s3d.material(s3d.cone("hurricane_bowl", 34, 104, d2=86), *GLASS), z=120)
        liquid = s3d.at(s3d.material(s3d.cone("punch_liquid", 28, 76, d2=68), *PUNCH), z=124)
        straw = s3d.at(s3d.material(s3d.cylinder("green_straw", 8, 120), *STRAW), x=18, y=0, z=150)
        slice_or = s3d.at(s3d.material(s3d.cylinder("orange_slice", 44, 8), *ORANGE), x=-24, y=0, z=216, ry=90)
    return s3d.assembly("glass_hurricane_tall", foot, stem, bowl, liquid, straw, slice_or)
