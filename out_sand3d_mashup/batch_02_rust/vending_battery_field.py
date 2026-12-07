"""Field-deployed solar-battery vending kiosk with side battery pack 1360x860x2040 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#6E6850")
STEEL = ("steel", "#3C4046")
HEADER = ("light", "#FFD84C")
SCREEN = ("light", "#44E878")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1360, 860, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_1", 1320, 820, 1720), *BODY), x=0, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_1", 1200, 32, 180), *HEADER), x=0, y=-418, z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("screen_1", 980, 28, 420), *SCREEN), x=-80, y=-416, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_1", 160, 48, 280), *STEEL), x=520, y=-426, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_1", 1080, 80, 260), *STEEL), x=0, y=-420, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1380, 880, 100), *STEEL), z=1820))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("antenna_mast", 34, 420), *STEEL), x=540, y=290, z=1920))
        parts.append(s3d.at(s3d.material(s3d.sphere("beacon_tip", 74), *HEADER), x=540, y=290, z=2300))
    return s3d.assembly("vending_battery_field", *parts)
