"""Neon-crowned compound shop vending machine with side price board 1280x880x2240 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#38424C")
STEEL = ("steel", "#2A2E33")
GLASS = ("glass", "#D0ECF4")
HEADER = ("light", "#3EE8FF")
SCREEN = ("light", "#FFAA2B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1280, 880, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_1", 1240, 840, 1920), *BODY), x=0, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_1", 1120, 32, 180), *HEADER), x=0, y=-428, z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("glass_bay_1", 920, 28, 920), *GLASS), x=-90, y=-426, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_1", 160, 44, 280), *STEEL), x=480, y=-434, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_1", 1000, 80, 260), *STEEL), x=0, y=-430, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1300, 900, 100), *STEEL), z=2020))
    parts.append(s3d.at(s3d.material(s3d.wedge("rain_canopy", 1360, 360, 120), *STEEL), y=-580, z=2020))
    return s3d.assembly("vending_neon_shop", *parts)
