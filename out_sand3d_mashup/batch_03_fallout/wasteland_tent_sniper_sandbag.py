"""Sandbag-ringed low-profile wasteland sniper tarp shelter (2500x2400x1520mm)."""
import sand3d as s3d

TARP = ("fabric", "#6A5F4A")
FRAME = ("painted_metal", "#8A7B5E")
WOOD = ("pine", "#7E6242")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFD878")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("floor_deck", 2500, 2400, 70), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_fl", 76, 76, 1380), *STEEL), x=-1170, y=-1120, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("post_fr", 76, 76, 1380), *STEEL), x=1170, y=-1120, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("post_bl", 76, 76, 942), *STEEL), x=-1170, y=1120, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("post_br", 76, 76, 942), *STEEL), x=1170, y=1120, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 2380, 44, 942), *FRAME), y=1120, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("sloped_roof", 2660, 2600, 48), *TARP), z=1216, rx=-14))
    return s3d.assembly("wasteland_tent_sniper_sandbag", *parts)
