"""Scrap-welded trade kiosk with corrugated canopy and glowing neon bar 1220x920x2160 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#7E442B")
STEEL = ("steel", "#3A3F45")
HEADER = ("light", "#FF66C4")
SCREEN = ("light", "#FFE45E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1220, 920, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_1", 1180, 880, 1840), *BODY), x=0, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_1", 1060, 32, 180), *HEADER), x=0, y=-448, z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("screen_1", 840, 28, 420), *SCREEN), x=-80, y=-446, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_1", 160, 48, 280), *STEEL), x=450, y=-456, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_1", 940, 80, 260), *STEEL), x=0, y=-450, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1240, 940, 100), *STEEL), z=1940))
    parts.append(s3d.at(s3d.material(s3d.wedge("rain_canopy", 1300, 360, 120), *STEEL), y=-600, z=1940))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("antenna_mast", 34, 420), *STEEL), x=470, y=320, z=2040))
        parts.append(s3d.at(s3d.material(s3d.sphere("beacon_tip", 74), *HEADER), x=470, y=320, z=2420))
    return s3d.assembly("vending_salvage_arcade", *parts)
