"""Glowing nixie-tube wasteland settlement rad-readout post (520x460x1680mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#5A4B3C")
TRIM = ("painted_metal", "#C88A32")
STEEL = ("steel", "#2A2E34")
CONCRETE = ("concrete", "#787A74")
GLOW = ("light", "#FF7828")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_block", 480, 480, 180), *CONCRETE), z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole", 88, 1220), *STEEL), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("meter_head", 340, 240, 320), *BODY), z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("rad_screen", 240, 20, 140), *GLOW), y=-124, z=1090))
    parts.append(s3d.at(s3d.material(s3d.box("solar_panel", 520, 420, 34), *TRIM), z=1420, rx=24))
    return s3d.assembly("geiger_stand_nixie_post", *parts)
