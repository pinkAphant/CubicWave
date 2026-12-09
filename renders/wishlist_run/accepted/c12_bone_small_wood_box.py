"""Rust C12 bone skin small wood box seated at z=0: bleached bone (#d9d2c5) and driedleather (#5a3825) compact stash crate with hinged lid, padlock hasp, and slatted sides. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BONE = ("birch", "#d9d2c5")
LEATHER = ("leather", "#5a3825")
IRON = ("steel", "#3b3f45")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("crate_floor", 350, 380, 24), *BONE))
    for sx in (-163, 163):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_{sx}", 24, 380, 226), *BONE), x=sx, z=24))
    for sy in (-178, 178):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_{sy}", 302, 24, 226), *BONE), y=sy, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("lid", 350, 380, 24), *BONE), z=250))
    parts.append(s3d.at(s3d.material(s3d.box("strap_front", 40, 12, 274), *LEATHER), y=-190, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("strap_back", 40, 12, 274), *LEATHER), y=190, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("padlock", 44, 20, 56), *IRON), y=-196, z=210))
    return s3d.assembly("c12_bone_small_wood_box", *parts)
