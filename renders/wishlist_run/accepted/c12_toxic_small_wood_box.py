"""Compact hinged acid-green and corroded-iron toxic stash crate."""
import sand3d as s3d

GREEN = ("painted_metal", "#65c728")
IRON = ("steel", "#4a4e52")
LOCK = ("brass", "#d8a84e")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("crate_floor", 350, 380, 24), *IRON), z=0))
    for sx in (-163, 163):
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_side_{sx}", 24, 380, 496), *GREEN), x=sx, z=24))
    for sy in (-178, 178):
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_end_{sy}", 302, 24, 496), *GREEN), y=sy, z=24))
    for sy in (-120, 0, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_front_{sy}", 24, 24, 496), *IRON), y=-190, x=sy, z=24))
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_back_{sy}", 24, 24, 496), *IRON), y=190, x=sy, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("hinged_lid", 350, 380, 30), *GREEN), z=520))
    parts.append(s3d.at(s3d.material(s3d.box("padlock_hasp", 48, 24, 90), *LOCK), y=-190, z=470))
    return s3d.assembly("c12_toxic_small_wood_box", *parts)
