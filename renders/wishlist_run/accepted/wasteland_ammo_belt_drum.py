"""Heavy-caliber steel linked-ammo box can with wire handle and brass belt stub."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C583E")
STEEL = ("steel", "#363A40")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    # Stamped steel ammo can (300 x 160 x 140)
    parts.append(s3d.at(s3d.material(s3d.box("can_body", 300, 160, 136), *OLIVE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("can_lid", 308, 168, 16), *OLIVE), z=136))

    # Top wire carry handle (z = 152..290)
    parts.append(s3d.at(s3d.material(s3d.box("handle_arm_l", 12, 12, 138), *STEEL), x=-110, z=152))
    parts.append(s3d.at(s3d.material(s3d.box("handle_arm_r", 12, 12, 138), *STEEL), x=110, z=152))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip", 232, 16, 16), *STEEL), z=274))

    # Front clamp latch
    parts.append(s3d.at(s3d.material(s3d.box("clamp_latch", 36, 16, 56), *STEEL), y=-86, z=108))

    # Protruding linked brass cartridge belt stub on +X side (reaches x=+340 -> 340 mm total width)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("belt_stub", 44, 40), *BRASS), x=150, z=68, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("belt_round_1", 22, 36), *BRASS), x=190, y=-14, z=68, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("belt_round_2", 22, 36), *BRASS), x=190, y=14, z=68, ry=90))

    return s3d.assembly("wasteland_ammo_belt_drum", *parts)
