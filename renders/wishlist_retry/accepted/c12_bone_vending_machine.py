"""Rust C12 bone skin vending machine seated at z=0."""
import sand3d as s3d

BONE = ("ceramic", "#D9D2C5")
LEATHER = ("leather", "#5A3825")
STEEL = ("steel", "#343A40")
GLOW = ("light", "#FF5C35")
GLASS = ("glass", "#DFF2F8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 620, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet", 760, 560, 1720), *BONE), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("leather_wrap", 780, 580, 420), *LEATHER), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 520, 24, 760), *GLASS), x=-60, y=-290, z=820))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 140, 36, 220), *STEEL), x=260, y=-298, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("chute", 480, 80, 220), *LEATHER), x=-40, y=-300, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow", 680, 36, 120), *GLOW), y=-290, z=1680))
    return s3d.assembly("c12_bone_vending_machine", *parts)
