"""Large Rust wooden loot chest with iron corner straps and padlock clasp 1360x660x640 mm."""
import sand3d as s3d

WOOD = ("oak", "#946A40")
TRIM = ("walnut", "#6E4A2C")
IRON = ("steel", "#3A3F45")
LOCK = ("brass", "#C0963E")


def build():
    parts = []
    for sx in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 110, 620, 60), *IRON), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_body", 1360, 660, 520), *WOOD), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 1386, 686, 60), *WOOD), z=580))
    parts.append(s3d.at(s3d.material(s3d.box("strap_1", 44, 696, 584), *IRON), x=-516, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_2", 44, 696, 584), *IRON), x=0, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_3", 44, 696, 584), *IRON), x=516, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 36, 180, 44), *IRON), x=-698, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 36, 180, 44), *IRON), x=698, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("padlock", 76, 36, 98), *LOCK), y=-348, z=520))
    return s3d.assembly("box_large_wood_chest", *parts)
