"""Twin-pole military olive command-post field pavilion (3600x3200x2480mm)."""
import sand3d as s3d

TARP = ("fabric", "#4E5B42")
FRAME = ("painted_metal", "#2F352A")
WOOD = ("pine", "#7E6242")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFD878")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("floor_tarp", 3600, 3200, 40), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("corner_post_-1680_-1480", 68, 68, 1636), *STEEL), x=-1680, y=-1480, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("corner_post_-1680_1480", 68, 68, 1636), *STEEL), x=-1680, y=1480, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("corner_post_1680_-1480", 68, 68, 1636), *STEEL), x=1680, y=-1480, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("corner_post_1680_1480", 68, 68, 1636), *STEEL), x=1680, y=1480, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 32, 3000, 1587), *TARP), x=-1700, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 32, 3000, 1587), *TARP), x=1700, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("rear_wall", 3400, 32, 1587), *TARP), y=1500, z=40))
    parts.append(s3d.at(s3d.material(s3d.wedge("gable_roof", 3720, 3320, 844, top=180), *TARP), z=1636))
    return s3d.assembly("wasteland_tent_command_pavilion", *parts)
