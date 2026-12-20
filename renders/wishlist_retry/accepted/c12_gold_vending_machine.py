"""Armored gold and obsidian vending machine with glass display and chute."""
import sand3d as s3d

WIDTH = 800
DEPTH = 700
HEIGHT = 1900
GOLD = ("painted_metal", "#d4a843")
OBSIDIAN = ("painted_metal", "#1c1d21")
GLASS = ("glass", "#a8d4e8")
LIGHT = ("light", "#ffe6a3")
DARK = ("painted_metal", "#0e0f11")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("recessed_plinth", 760, 660, 100), *OBSIDIAN), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_armored_body", 800, 700, 1000), *GOLD), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("upper_obsidian_head", 800, 700, 800), *OBSIDIAN), z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("glass_display_front", 520, 24, 520), *GLASS), x=-70, y=-356, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("illuminated_header_bar", 680, 30, 100), *LIGHT), y=-355, z=1780))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_panel", 180, 30, 260), *DARK), x=270, y=-355, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("dispensing_chute", 520, 40, 220), *DARK), x=-70, y=-350, z=250))
    parts.append(s3d.at(s3d.material(s3d.box("chute_lip", 560, 70, 30), *GOLD), x=-70, y=-335, z=220))
    return s3d.assembly("c12_gold_vending_machine", *parts)
