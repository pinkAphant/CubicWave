"""Armored wall window fitted with vertical slit firing embrasures 2600x320x2600 mm."""
import sand3d as s3d

WALL = ("painted_metal", "#525E66")
EMBR = ("steel", "#363B40")
SLIT = ("brushed_steel", "#687078")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("wall_lower", 2600, 260, 1020), *WALL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wall_upper", 2600, 260, 580), *WALL), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("wall_left", 650, 260, 1000), *WALL), x=-975, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("wall_right", 650, 260, 1000), *WALL), x=975, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("embr_sill", 1360, 320, 70), *EMBR), z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("embr_head", 1360, 320, 70), *EMBR), z=1950))
    for sx in (-460, 0, 460):
        parts.append(s3d.at(s3d.material(s3d.box(f"vert_shield_{sx}", 260, 300, 880), *SLIT), x=sx, z=1080))
    return s3d.assembly("wall_vert_embrasure", *parts)
