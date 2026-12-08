"""Retro tin rocket-ship coin bank with three swept fins and porthole."""
import sand3d as s3d

RED = ("painted_metal", "#D43832")
WHITE = ("painted_metal", "#E8ECEF")
GLASS = ("glass", "#8ED0EC")
STEEL = ("brushed_steel", "#B8C2CC")


def build():
    parts = []
    with s3d.facets(20):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rocket_body", 76, 128), *RED), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("rocket_nose", 76, 72, d2=0), *WHITE), z=152))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rocket_base", 84, 24), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("porthole_rim", 42, 12), *STEEL), y=-38, z=104, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("porthole_glass", 30, 14), *GLASS), y=-40, z=104, rx=90))
    for i, (x, y) in enumerate(((0, 48), (-42, -24), (42, -24))):
        parts.append(s3d.at(s3d.material(s3d.box(f"tail_fin_{i}", 10, 34, 64), *RED), x=x, y=y, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("coin_slot_plate", 34, 18, 10), *STEEL), z=214))
    return s3d.assembly("bank_rocket_ship_tin", *parts)
