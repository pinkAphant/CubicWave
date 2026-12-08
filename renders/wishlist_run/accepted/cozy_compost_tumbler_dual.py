"""Dual-chamber rotating backyard compost tumbler on steel A-frame."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
DRUM = ("plastic", "#2E3440")
DOOR = ("plastic", "#4E8A4A")
ACCENT = ("painted_metal", "#C87832")


def build():
    parts = []
    # Steel A-frame stand seated at z=0
    for sx in (-280, 280):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_f_{sx}", 44, 44, 520), *STEEL), x=sx, y=-180, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_b_{sx}", 44, 44, 520), *STEEL), x=sx, y=180, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_cross_{sx}", 44, 400, 44), *STEEL), x=sx, y=0, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("stand_base_bar", 604, 44, 44), *STEEL), y=0, z=20))

    # Twin octagonal compost drums
    with s3d.facets(8):
        for dx in (-180, 180):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"compost_drum_{dx}", 340, 360), *DRUM), x=dx, z=560))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drum_lid_{dx}", 356, 36), *ACCENT), x=dx, z=920 - 36))

    # Sliding green access doors
    for dx in (-180, 180):
        parts.append(s3d.at(s3d.material(s3d.box(f"access_door_{dx}", 180, 24, 220), *DOOR), x=dx, y=-168, z=620))

    return s3d.assembly("cozy_compost_tumbler_dual", *parts)
