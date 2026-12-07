"""Concrete-base interstate roadside rad-meter warning pylon (640x640x1840mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#6C6E68")
TRIM = ("painted_metal", "#D8A628")
STEEL = ("steel", "#2A2E34")
CONCRETE = ("concrete", "#787A74")
GLOW = ("light", "#FFB836")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 640, 640, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stanchion", 160, 160, 1280), *STEEL), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("sensor_head", 340, 260, 340), *BODY), z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("meter_display", 240, 20, 160), *GLOW), y=-134, z=1420))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.dome("strobe_dome", 160, 140), *GLOW), z=1660))
    return s3d.assembly("geiger_stand_highway_pylon", *parts)
