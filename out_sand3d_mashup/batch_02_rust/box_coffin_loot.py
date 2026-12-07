"""Hexagonal pinewood loot coffin storage box with iron cross straps 1680x680x560 mm."""
import sand3d as s3d

WOOD = ("walnut", "#6E4D36")
TRIM = ("oak", "#865E40")
IRON = ("steel", "#383C40")
LOCK = ("brass", "#B8903C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("coffin_mid", 1400, 680, 500), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("coffin_end_l", 260, 500, 500), *WOOD), x=-710, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("coffin_end_r", 260, 500, 500), *WOOD), x=710, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("coffin_lid", 1440, 700, 60), *TRIM), z=500))
    parts.append(s3d.at(s3d.material(s3d.box("strap_1", 44, 716, 564), *IRON), x=-638, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("strap_2", 44, 716, 564), *IRON), x=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("strap_3", 44, 716, 564), *IRON), x=638, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 36, 180, 44), *IRON), x=-858, z=250))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 36, 180, 44), *IRON), x=858, z=250))
    return s3d.assembly("box_coffin_loot", *parts)
