"""Weighted rubber-base yellow-and-black chevron delineator wall (1800x520x1040mm)."""
import sand3d as s3d

PRI = ("painted_metal", "#F4C400")
SEC = ("painted_metal", "#1E2228")
LIGHT = ("light", "#FF3B30")
STEEL = ("steel", "#2D323A")
RUBBER = ("rubber", "#1C1F24")
GLASS = ("glass", "#C8E0EC")


def build():
    parts = []
    # Weighted rubber-base chevron delineator wall
    parts.append(s3d.at(s3d.material(s3d.box("rub_foot_1", 320, 520, 80), *RUBBER), x=-680))
    parts.append(s3d.at(s3d.material(s3d.box("post_2", 70, 70, 920), *STEEL), x=-680, z=80))
    parts.append(s3d.material(s3d.box("rub_foot_3", 320, 520, 80), *RUBBER))
    parts.append(s3d.at(s3d.material(s3d.box("post_4", 70, 70, 920), *STEEL), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("rub_foot_5", 320, 520, 80), *RUBBER), x=680))
    parts.append(s3d.at(s3d.material(s3d.box("post_6", 70, 70, 920), *STEEL), x=680, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("board_7", 1800, 56, 520), *PRI), z=440))
    parts.append(s3d.at(s3d.material(s3d.box("chev_8", 140, 64, 480), *SEC), x=-600, z=460, ry=25))
    parts.append(s3d.at(s3d.material(s3d.box("chev_9", 140, 64, 480), *SEC), x=-200, z=460, ry=25))
    parts.append(s3d.at(s3d.material(s3d.box("chev_10", 140, 64, 480), *SEC), x=200, z=460, ry=25))
    parts.append(s3d.at(s3d.material(s3d.box("chev_11", 140, 64, 480), *SEC), x=600, z=460, ry=25))
    return s3d.assembly("police_barricade_chevron_wall", *parts)
