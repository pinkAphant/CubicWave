"""Salvaged glass-front snack vending machine with illuminated item shelves 1060x840x1980 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#9C342B")
STEEL = ("steel", "#383D43")
GLASS = ("glass", "#D2EEF4")
HEADER = ("light", "#FFE066")
ITEM = ("painted_metal", "#3E8C62")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1060, 840, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_1", 1020, 800, 1660), *BODY), x=0, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_1", 900, 32, 180), *HEADER), x=0, y=-408, z=1540))
    parts.append(s3d.at(s3d.material(s3d.box("glass_bay_1", 700, 28, 920), *GLASS), x=-90, y=-406, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_1", 160, 44, 280), *STEEL), x=370, y=-414, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_1", 780, 80, 260), *STEEL), x=0, y=-410, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1080, 860, 100), *STEEL), z=1760))
    return s3d.assembly("vending_snack_glass", *parts)
