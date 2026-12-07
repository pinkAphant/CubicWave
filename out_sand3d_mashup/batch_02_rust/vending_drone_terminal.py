"""Outpost drone delivery marketplace terminal with dual screens and beacon 1420x920x2280 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#48545E")
STEEL = ("steel", "#34393E")
HEADER = ("light", "#FF8824")
SCREEN = ("light", "#4CE4FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1420, 920, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_1", 1380, 880, 1960), *BODY), x=0, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_1", 1260, 32, 180), *HEADER), x=0, y=-448, z=1840))
    parts.append(s3d.at(s3d.material(s3d.box("screen_1", 1040, 28, 420), *SCREEN), x=-80, y=-446, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_1", 160, 48, 280), *STEEL), x=550, y=-456, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_1", 1140, 80, 260), *STEEL), x=0, y=-450, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1440, 940, 100), *STEEL), z=2060))
    parts.append(s3d.at(s3d.material(s3d.wedge("rain_canopy", 1500, 360, 120), *STEEL), y=-600, z=2060))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("antenna_mast", 34, 420), *STEEL), x=570, y=320, z=2160))
        parts.append(s3d.at(s3d.material(s3d.sphere("beacon_tip", 74), *HEADER), x=570, y=320, z=2540))
    return s3d.assembly("vending_drone_terminal", *parts)
