"""Classic Rust armored steel vending machine with backlit header and drop chute 1120x860x2060 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#4C5A64")
STEEL = ("steel", "#363B40")
SCREEN = ("light", "#58E0FF")
HEADER = ("light", "#FFAA2B")
GLASS = ("glass", "#C8E4EE")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1120, 860, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_1", 1080, 820, 1740), *BODY), x=0, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_1", 960, 32, 180), *HEADER), x=0, y=-418, z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("screen_1", 740, 28, 420), *SCREEN), x=-80, y=-416, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_1", 160, 48, 280), *STEEL), x=400, y=-426, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("drop_chute_1", 840, 80, 260), *STEEL), x=0, y=-420, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1140, 880, 100), *STEEL), z=1840))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("antenna_mast", 34, 420), *STEEL), x=420, y=290, z=1940))
        parts.append(s3d.at(s3d.material(s3d.sphere("beacon_tip", 74), *HEADER), x=420, y=290, z=2320))
    return s3d.assembly("vending_armored_rust", *parts)
