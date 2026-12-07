"""White-and-red medical supply dispenser terminal with glowing cross header 1040x820x2020 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#D6D8DC")
RED = ("painted_metal", "#C4322B")
STEEL = ("steel", "#3E4348")
GLASS = ("glass", "#D2EEF4")
HEADER = ("light", "#FF4840")
SCREEN = ("light", "#70E4FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1040, 820, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_1", 1000, 780, 1700), *BODY), x=0, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_1", 880, 32, 180), *HEADER), x=0, y=-398, z=1580))
    parts.append(s3d.at(s3d.material(s3d.box("glass_bay_1", 680, 28, 920), *GLASS), x=-90, y=-396, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_1", 160, 44, 280), *STEEL), x=360, y=-404, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_1", 760, 80, 260), *STEEL), x=0, y=-400, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1060, 840, 100), *STEEL), z=1800))
    return s3d.assembly("vending_medical_supply", *parts)
