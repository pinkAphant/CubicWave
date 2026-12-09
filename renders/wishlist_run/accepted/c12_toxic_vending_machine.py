"""Rust C12 toxic skin vending machine seated at z=0: acid green and corroded iron armored vending machine with glass display front, keypad, and chute."""
import sand3d as s3d

GREEN = ("painted_metal", "#65C728")
IRON = ("steel", "#4A4E52")
GLASS = ("glass", "#D8F5E0")
DARK = ("painted_metal", "#23282A")
LIGHT = ("light", "#B8FF42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 520, 80), *IRON), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet", 800, 520, 1720), *GREEN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 520, 24, 760), *GLASS), x=-60, y=-268, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 140, 30, 220), *DARK), x=280, y=-272, z=820))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 520, 40, 220), *DARK), x=-60, y=-270, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("header_light", 680, 30, 120), *LIGHT), y=-272, z=1640))
    return s3d.assembly("c12_toxic_vending_machine", *parts)
