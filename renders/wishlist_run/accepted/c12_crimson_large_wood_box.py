"""Rust C12 crimson skin large wood box seated at z=0."""
import sand3d as s3d

WOOD = ("oak", "#9e1b24")
TRIM = ("brass", "#c59b27")
STEEL = ("brushed_steel", "#aeb5bc")
DARK = ("steel", "#353a40")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("crate_floor", 500, 550, 40), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_front", 500, 36, 820), *WOOD), y=-257, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_back", 500, 36, 820), *WOOD), y=257, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_left", 36, 478, 820), *WOOD), x=-232, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_right", 36, 478, 820), *WOOD), x=232, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 500, 550, 40), *WOOD), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("crate_band_front", 500, 20, 40), *TRIM), y=-275, z=430))
    parts.append(s3d.at(s3d.material(s3d.box("crate_band_back", 500, 20, 40), *TRIM), y=275, z=430))
    parts.append(s3d.at(s3d.material(s3d.box("crate_latch", 70, 24, 100), *TRIM), y=-283, z=800))
    return s3d.assembly("c12_crimson_large_wood_box", *parts)
