"""Steel window wall fitted with horizontal armored firing embrasure 2600x320x2600 mm."""
import sand3d as s3d

WALL = ("concrete", "#747678")
EMBR = ("steel", "#3A3F45")
LOUVER = ("painted_metal", "#525C64")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("wall_lower", 2600, 260, 1020), *WALL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wall_upper", 2600, 260, 580), *WALL), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("wall_left", 650, 260, 1000), *WALL), x=-975, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("wall_right", 650, 260, 1000), *WALL), x=975, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("embr_frame", 1360, 320, 70), *EMBR), z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("embr_top", 1360, 320, 70), *EMBR), z=1950))
    parts.append(s3d.at(s3d.material(s3d.box("louver_lower", 1300, 300, 280), *LOUVER), z=1090))
    parts.append(s3d.at(s3d.material(s3d.box("louver_upper", 1300, 300, 320), *LOUVER), z=1630))
    return s3d.assembly("wall_horiz_embrasure", *parts)
