"""Bone-Ribbed Shaman Shield 580x160x820 mm seated at z=0: stretched leather hide frame crossed by curved plastic rib bones and skull centerpiece."""
import sand3d as s3d

LEATHER = ("leather", "#6E543C")
BONE = ("plastic", "#DFD8C8")
STEEL = ("steel", "#34383F")


def build():
    parts = []
    # Stretched leather hide shield body (580 x 44 x 820)
    parts.append(s3d.at(s3d.material(s3d.box("hide_frame", 580, 44, 820), *LEATHER), y=10, z=0))
    # Curved bone ribs across the face
    for rz in (140, 320, 500, 680):
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_{rz}", 520, 24, 34), *BONE), y=-20, z=rz, ry=6))
    # Central skull centerpiece (facets(8))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("skull_boss", 140), *BONE), y=-44, z=410))
    return s3d.assembly("rpg_shield_bone_ribbed", *parts)
