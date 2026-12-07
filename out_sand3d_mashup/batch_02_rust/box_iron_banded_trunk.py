"""Domed iron-banded storage trunk with reinforced lid slats 1240x620x680 mm."""
import sand3d as s3d

WOOD = ("walnut", "#6A4B32")
IRON = ("steel", "#3E4348")
BRASS = ("brass", "#C49C44")
LOCK = ("brass", "#B58D3D")


def build():
    parts = []
    for sx in (-500, 500):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 110, 580, 60), *IRON), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_body", 1240, 620, 510), *WOOD), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("lid_rim", 1264, 644, 54), *WOOD), z=570))
    parts.append(s3d.at(s3d.material(s3d.box("lid_crown", 1200, 500, 56), *WOOD), z=624))
    parts.append(s3d.at(s3d.material(s3d.box("strap_1", 44, 656, 574), *IRON), x=-471, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_2", 44, 656, 574), *IRON), x=0, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_3", 44, 656, 574), *IRON), x=471, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 36, 180, 44), *IRON), x=-638, z=315))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 36, 180, 44), *IRON), x=638, z=315))
    parts.append(s3d.at(s3d.material(s3d.box("padlock", 76, 36, 98), *LOCK), y=-328, z=510))
    return s3d.assembly("box_iron_banded_trunk", *parts)
