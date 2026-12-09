"""Rust C12 crimson skin vending machine seated at z=0: crimson (#9e1b24) and weathered brass (#c59b27) armored vending machine with glass display front, keypad, and chute."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#9E1B24")
BRASS = ("brushed_steel", "#C59B27")
GLASS = ("glass", "#D8F0F2")
DARK = ("steel", "#23262A")
LIGHT = ("light", "#FFD166")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 520, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet", 800, 520, 1820), *CRIMSON), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 520, 24, 900), *GLASS), x=-80, y=-272, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 160, 40, 240), *DARK), x=270, y=-280, z=820))
    parts.append(s3d.at(s3d.material(s3d.box("chute", 520, 60, 220), *DARK), x=-80, y=-280, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("header_light", 720, 40, 120), *LIGHT), y=-280, z=1720))
    return s3d.assembly("c12_crimson_vending_machine", *parts)
