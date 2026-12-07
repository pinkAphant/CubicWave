"""Walnut woodgrain vintage disco floorstander with top acoustic horn (560x480x1120mm)."""
import sand3d as s3d

CAB = ("walnut", "#6B4226")
TRIM = ("painted_metal", "#D8A84E")
NEON = ("light", "#22262C")
CONE = ("rubber", "#14161A")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Multi-driver vertical disco PA speaker cabinet
    parts.append(s3d.material(s3d.box("feet_1", 500, 420, 40), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_2", 540, 460, 1080), *CAB), z=40))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_3", 320, 26), *CONE), y=-228, z=320, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_4", 320, 20), *TRIM), y=-236, z=320, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_5", 320, 26), *CONE), y=-228, z=680, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_6", 320, 20), *TRIM), y=-236, z=680, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("top_horn_7", 460, 360, 220), *TRIM), z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("horn_slot_8", 380, 380, 140), *CONE), z=1160))
    return s3d.assembly("disco_speaker_vintage_horn", *parts)
