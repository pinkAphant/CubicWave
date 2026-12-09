"""Rust C12 cobalt skin vending machine seated at z=0: cobalt blue (#1e4fa3) and brushed steel (#8a929a) armored vending machine with glass display front, keypad, and chute."""
import sand3d as s3d

COBALT = ("painted_metal", "#1E4FA3")
STEEL = ("brushed_steel", "#8A929A")
GLASS = ("glass", "#B8D8E8")
DARK = ("painted_metal", "#22262C")
GLOW = ("light", "#FFD166")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 520, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("body", 800, 520, 1820), *COBALT), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 420, 20, 900), *GLASS), x=-120, y=-270, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 160, 30, 220), *DARK), x=220, y=-275, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("chute", 420, 40, 200), *DARK), x=-120, y=-280, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow", 700, 30, 120), *GLOW), y=-275, z=1700))
    return s3d.assembly("c12_cobalt_vending_machine", *parts)
