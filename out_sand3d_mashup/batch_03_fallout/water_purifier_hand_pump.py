"""Cast-iron wasteland settlement hand-pump wellhead purifier (780x780x1460mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#484E4A")
TRIM = ("painted_metal", "#7A4A34")
STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D8F4FA")
WATER = ("light", "#52D8FF")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("well_collar", 680, 220), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_body", 240, 1020), *MAIN), z=220))
        parts.append(s3d.at(s3d.material(s3d.dome("pump_cap", 260, 120), *TRIM), z=1240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_pipe", 76, 360), *COPPER), y=-120, z=840, rx=-72))
    parts.append(s3d.at(s3d.material(s3d.box("pump_handle", 56, 540, 56), *TRIM), y=240, z=1080, rx=20))
    parts.append(s3d.at(s3d.material(s3d.box("water_basin", 440, 380, 140), *WATER), y=-240, z=0))
    return s3d.assembly("water_purifier_hand_pump", *parts)
