"""Armored gold and obsidian vending machine with glass display."""
import sand3d as s3d

GOLD = ("brass", "#d4a843")
OBSIDIAN = ("painted_metal", "#1c1d21")
GLASS = ("glass", "#d8f0f2")
LIGHT = ("light", "#ffe6a3")
CHROME = ("chrome", "#c5cdd3")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 520, 80), *OBSIDIAN), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_cabinet", 800, 520, 1820), *GOLD), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("obsidian_front_panel", 720, 24, 1700), *OBSIDIAN), y=-266, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("glass_display", 420, 18, 760), *GLASS), x=-100, y=-282, z=820))
    parts.append(s3d.at(s3d.material(s3d.box("interior_backlight", 380, 12, 700), *LIGHT), x=-100, y=-245, z=850))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 120, 30, 180), *CHROME), x=220, y=-285, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 420, 40, 220), *OBSIDIAN), x=-100, y=-280, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 30, 40, 220), *CHROME), x=250, y=-290, z=520))
    return s3d.assembly("c12_gold_vending_machine", *parts)
