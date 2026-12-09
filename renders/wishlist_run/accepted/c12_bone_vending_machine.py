"""Rust C12 bone skin vending machine seated at z=0: bleached bone (#d9d2c5) and driedleather (#5a3825) armored vending machine with glass display front, keypad, and chute. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BONE = ("ceramic", "#d9d2c5")
LEATHER = ("leather", "#5a3825")
STEEL = ("steel", "#353a40")
GLASS = ("glass", "#b8d4dc")
LIGHT = ("light", "#ff9a3c")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 600, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet", 800, 600, 1820), *BONE), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("leather_band", 820, 620, 120), *LEATHER), z=900))
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 560, 20, 760), *GLASS), x=-60, y=-310, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 140, 30, 220), *STEEL), x=280, y=-315, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("chute", 520, 60, 220), *LEATHER), x=-60, y=-330, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("header_light", 680, 30, 120), *LIGHT), y=-315, z=1680))
    return s3d.assembly("c12_bone_vending_machine", *parts)
