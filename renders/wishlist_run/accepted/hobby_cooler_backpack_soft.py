"""Insulated soft-sided cooler backpack with front bottle opener pocket (340x240x440 mm)."""
import sand3d as s3d

FAB = ("fabric", "#2E6B62")
RUB = ("rubber", "#1E2024")
ORANGE = ("plastic", "#FF924C")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("rubber_base", 320, 220, 24), *RUB), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_body", 340, 240, 340), *FAB), z=24))
    parts.append(s3d.at(s3d.material(s3d.box("front_pocket", 260, 48, 220), *FAB), y=-130, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("zipper_pull", 16, 16, 36), *ORANGE), x=110, y=-130, z=250))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bottle_loop", 64, 120), *STEEL), x=-120, y=-130, z=120))
    asm = s3d.assembly("hobby_cooler_backpack_soft", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
