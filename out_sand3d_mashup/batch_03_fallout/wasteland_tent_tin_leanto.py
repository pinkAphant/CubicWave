"""Corrugated-sheetmetal scrap lean-to shanty shelter (2600x2200x2100mm)."""
import sand3d as s3d

TARP = ("fabric", "#6E523E")
FRAME = ("painted_metal", "#4A4E52")
WOOD = ("pine", "#7E6242")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFD878")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("floor_deck", 2600, 2200, 70), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_fl", 76, 76, 1960), *STEEL), x=-1220, y=-1020, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("post_fr", 76, 76, 1960), *STEEL), x=1220, y=-1020, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("post_bl", 76, 76, 1302), *STEEL), x=-1220, y=1020, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("post_br", 76, 76, 1302), *STEEL), x=1220, y=1020, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 2480, 44, 1302), *FRAME), y=1020, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("sloped_roof", 2760, 2400, 48), *TARP), z=1680, rx=-14))
    return s3d.assembly("wasteland_tent_tin_leanto", *parts)
