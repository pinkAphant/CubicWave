"""Military green ammo dispenser vending machine with armored hood 1160x900x2120 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#485842")
STEEL = ("steel", "#34393E")
HEADER = ("light", "#FF5238")
SCREEN = ("light", "#48F078")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1160, 900, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_1", 1120, 860, 1800), *BODY), x=0, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_1", 1000, 32, 180), *HEADER), x=0, y=-438, z=1680))
    parts.append(s3d.at(s3d.material(s3d.box("screen_1", 780, 28, 420), *SCREEN), x=-80, y=-436, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_1", 160, 48, 280), *STEEL), x=420, y=-446, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_1", 880, 80, 260), *STEEL), x=0, y=-440, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1180, 920, 100), *STEEL), z=1900))
    parts.append(s3d.at(s3d.material(s3d.wedge("rain_canopy", 1240, 360, 120), *STEEL), y=-590, z=1900))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("antenna_mast", 34, 420), *STEEL), x=440, y=310, z=2000))
        parts.append(s3d.at(s3d.material(s3d.sphere("beacon_tip", 74), *HEADER), x=440, y=310, z=2380))
    return s3d.assembly("vending_ammo_kiosk", *parts)
