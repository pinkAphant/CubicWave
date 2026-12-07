"""Solar-panel wasteland perimeter radiation warning beacon (720x560x1940mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#565E58")
TRIM = ("painted_metal", "#D6A228")
STEEL = ("steel", "#2A2E34")
CONCRETE = ("concrete", "#787A74")
GLOW = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_block", 480, 480, 180), *CONCRETE), z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole", 88, 1480), *STEEL), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("meter_head", 340, 240, 320), *BODY), z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("rad_screen", 240, 20, 140), *GLOW), y=-124, z=1350))
    parts.append(s3d.at(s3d.material(s3d.box("solar_panel", 720, 420, 34), *TRIM), z=1680, rx=24))
    return s3d.assembly("geiger_stand_solar_beacon", *parts)
