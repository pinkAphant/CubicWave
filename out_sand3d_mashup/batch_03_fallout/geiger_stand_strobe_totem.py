"""Rotating amber-strobe hazard dosimeter monitoring totem (500x500x1740mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#724A34")
TRIM = ("painted_metal", "#D8A424")
STEEL = ("steel", "#2A2E34")
CONCRETE = ("concrete", "#787A74")
GLOW = ("light", "#FFAA22")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 500, 500, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stanchion", 160, 160, 1180), *STEEL), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("sensor_head", 340, 260, 340), *BODY), z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("meter_display", 240, 20, 160), *GLOW), y=-134, z=1320))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.dome("strobe_dome", 160, 140), *GLOW), z=1560))
    return s3d.assembly("geiger_stand_strobe_totem", *parts)
