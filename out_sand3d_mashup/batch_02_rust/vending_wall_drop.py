"""Compact wall-hugging armored trade drop terminal on steel plinth 940x680x1860 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#525C64")
STEEL = ("steel", "#383D42")
HEADER = ("light", "#44E892")
SCREEN = ("light", "#A8F0FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 940, 680, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_1", 900, 640, 1540), *BODY), x=0, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_1", 780, 32, 180), *HEADER), x=0, y=-328, z=1420))
    parts.append(s3d.at(s3d.material(s3d.box("screen_1", 560, 28, 420), *SCREEN), x=-80, y=-326, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_1", 160, 48, 280), *STEEL), x=310, y=-336, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_1", 660, 80, 260), *STEEL), x=0, y=-330, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 960, 700, 100), *STEEL), z=1640))
    return s3d.assembly("vending_wall_drop", *parts)
