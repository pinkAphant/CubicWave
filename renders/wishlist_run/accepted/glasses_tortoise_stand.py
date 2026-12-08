"""Tortoiseshell reading glasses open with folded temples on an oak nose-bridge stand."""
import sand3d as s3d

TORTOISE = ("plastic", "#7A4422")
OAK = ("oak", "#9A6E40")


def build():
    parts = []
    # Carved oak nose-bridge stand seated at z=0
    stand_base = s3d.at(s3d.material(s3d.box("oak_stand_base", 56, 36, 12), *OAK), z=0)
    stand_nose = s3d.at(s3d.material(s3d.wedge("oak_stand_nose", 24, 24, 34), *OAK), z=12)
    parts.extend([stand_base, stand_nose])

    # Two rectangular tortoiseshell lenses + bridge + folded temples (z=26..62)
    for side, sx in [("left", -42), ("right", 42)]:
        lens = s3d.at(s3d.material(s3d.box(f"tortoise_lens_{side}", 52, 10, 36), *TORTOISE), x=sx, y=-12, z=26)
        temple = s3d.at(s3d.material(s3d.box(f"folded_temple_{side}", 10, 56, 10), *TORTOISE), x=sx + (22 if sx > 0 else -22), y=14, z=52)
        parts.extend([lens, temple])

    bridge = s3d.at(s3d.material(s3d.box("glasses_bridge", 32, 10, 10), *TORTOISE), y=-12, z=48)
    parts.append(bridge)

    return s3d.assembly("glasses_tortoise_stand", *parts)
