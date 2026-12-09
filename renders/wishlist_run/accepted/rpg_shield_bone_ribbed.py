"""Bone-Ribbed Shaman Shield 580x160x820 mm seated at z=0: stretched leather hide frame crossed by curved bone ribs and skull centerpiece."""
import sand3d as s3d

LEATHER = ("leather", "#6E543C")
BONE = ("plastic", "#DFD8C8")
DARK = ("steel", "#2A2C30")


def build():
    parts = []
    # Stretched leather hide frame (580 x 160 x 820)
    parts.append(s3d.at(s3d.material(s3d.box("shield_back", 580, 28, 820), *LEATHER), y=26, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shield_rim_l", 36, 120, 820), *LEATHER), x=-272, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shield_rim_r", 36, 120, 820), *LEATHER), x=272, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shield_rim_t", 580, 120, 36), *LEATHER), z=784))
    parts.append(s3d.at(s3d.material(s3d.box("shield_rim_b", 580, 120, 36), *LEATHER), z=0))
    # Curved bone ribs across the face
    for i, rz in enumerate((180, 340, 500, 660)):
        parts.append(s3d.at(s3d.material(s3d.box(f"bone_rib_{i}", 520, 24, 34), *BONE), y=-14, z=rz, ry=8 if i % 2 == 0 else -8))
    # Skull centerpiece
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("skull_crown", 150), *BONE), y=-40, z=420))
        parts.append(s3d.at(s3d.material(s3d.sphere("skull_jaw", 90), *BONE), y=-50, z=350))
    parts.append(s3d.at(s3d.material(s3d.box("skull_eye_l", 26, 20, 26), *DARK), x=-30, y=-105, z=470))
    parts.append(s3d.at(s3d.material(s3d.box("skull_eye_r", 26, 20, 26), *DARK), x=30, y=-105, z=470))
    return s3d.assembly("rpg_shield_bone_ribbed", *parts)
