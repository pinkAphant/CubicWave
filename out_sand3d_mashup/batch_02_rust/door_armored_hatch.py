"""Armored HQM single door with sliding peephole hatch and dual deadbolts 1180x260x2240 mm."""
import sand3d as s3d

ARMOR = ("steel", "#383D43")
FRAME = ("steel", "#2E3338")
PLATE = ("brushed_steel", "#5C646C")
BOLT = ("chrome", "#B5BDC4")
KEYPAD = ("plastic", "#1D2024")
LED = ("light", "#FF3B30")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 1180, 260, 48), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 110, 260, 2192), *FRAME), x=-535, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 110, 260, 2192), *FRAME), x=535, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1180, 260, 130), *FRAME), z=2110))
    parts.append(s3d.at(s3d.material(s3d.box("armor_leaf", 944, 84, 2050), *ARMOR), z=52))
    parts.append(s3d.at(s3d.material(s3d.box("peep_frame", 260, 32, 130), *PLATE), y=-48, z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("peep_slider", 140, 24, 90), *BOLT), x=40, y=-60, z=1540))
    parts.append(s3d.at(s3d.material(s3d.box("lock_bar_1", 864, 34, 64), *PLATE), y=-50, z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("lock_bar_2", 864, 34, 64), *PLATE), y=-50, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("codelock", 116, 48, 166), *KEYPAD), x=342, y=-62, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("led_red", 42, 14, 24), *LED), x=342, y=-86, z=1100))
    return s3d.assembly("door_armored_hatch", *parts)
