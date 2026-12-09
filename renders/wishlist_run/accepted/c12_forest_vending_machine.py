"""Rust C12 forest skin vending machine seated at z=0: olive drab (#4b5d36) and dark oak (#5c3a21) armored vending machine with glass display front, keypad, and chute."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4B5D36")
OAK = ("oak", "#5C3A21")
STEEL = ("brushed_steel", "#AEB5BC")
GLASS = ("glass", "#B8D8E8")
SCREEN = ("light", "#FFD166")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 520, 80), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet", 800, 520, 1820), *OLIVE), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 560, 20, 900), *GLASS), x=-60, y=-270, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 140, 30, 220), *STEEL), x=280, y=-275, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("chute", 420, 60, 200), *OAK), x=-60, y=-280, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("header_screen", 560, 30, 160), *SCREEN), x=-60, y=-275, z=1660))
    return s3d.assembly("c12_forest_vending_machine", *parts)
