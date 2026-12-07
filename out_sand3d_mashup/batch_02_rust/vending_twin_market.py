"""Twin-column outpost market vending station with shared awning 2040x880x2180 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#425464")
STEEL = ("steel", "#363B40")
HEADER = ("light", "#FFBA32")
SCREEN = ("light", "#58E8A8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 2040, 880, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_1", 980, 840, 1860), *BODY), x=-510, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_1", 860, 32, 180), *HEADER), x=-510, y=-428, z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("screen_1", 640, 28, 420), *SCREEN), x=-590, y=-426, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_1", 160, 48, 280), *STEEL), x=-160, y=-436, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_1", 740, 80, 260), *STEEL), x=-510, y=-430, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("cab_2", 980, 840, 1860), *BODY), x=510, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_2", 860, 32, 180), *HEADER), x=510, y=-428, z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("screen_2", 640, 28, 420), *SCREEN), x=430, y=-426, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_2", 160, 48, 280), *STEEL), x=860, y=-436, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_2", 740, 80, 260), *STEEL), x=510, y=-430, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 2060, 900, 100), *STEEL), z=1960))
    parts.append(s3d.at(s3d.material(s3d.wedge("rain_canopy", 2120, 360, 120), *STEEL), y=-580, z=1960))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("antenna_mast", 34, 420), *STEEL), x=880, y=300, z=2060))
        parts.append(s3d.at(s3d.material(s3d.sphere("beacon_tip", 74), *HEADER), x=880, y=300, z=2440))
    return s3d.assembly("vending_twin_market", *parts)
