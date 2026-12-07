"""Stemmed crystal martini glass with cocktail pick and two green olives (116x116x175 mm)."""
import sand3d as s3d

GLASS = ("glass", "#EAF6FA")
OLIVE = ("leaf", "#5C8A2E")
STEEL = ("chrome", "#D8DEE6")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("martini_foot", 84, 8, 16), *GLASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("martini_stem", 10, 92), *GLASS), z=8))
        parts.append(s3d.at(s3d.material(s3d.cone("martini_cone", 12, 72, 114), *GLASS), z=100))
        parts.append(s3d.at(s3d.material(s3d.sphere("olive_1", 18), *OLIVE), x=6, z=132))
        parts.append(s3d.at(s3d.material(s3d.sphere("olive_2", 18), *OLIVE), x=14, z=152))
    parts.append(s3d.at(s3d.material(s3d.box("cocktail_pick", 3, 3, 96), *STEEL), x=10, z=118, ry=22))
    return s3d.assembly("lounge_martini_glass_olive", *parts)
