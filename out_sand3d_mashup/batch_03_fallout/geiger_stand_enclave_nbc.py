"""Enclave obsidian-steel automated NBC sensor stanchion (480x480x1760mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#24282E")
TRIM = ("painted_metal", "#B83C28")
STEEL = ("steel", "#2A2E34")
CONCRETE = ("concrete", "#787A74")
GLOW = ("light", "#38F0FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 480, 480, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stanchion", 160, 160, 1200), *STEEL), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("sensor_head", 340, 260, 340), *BODY), z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("meter_display", 240, 20, 160), *GLOW), y=-134, z=1340))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.dome("strobe_dome", 160, 140), *GLOW), z=1580))
    return s3d.assembly("geiger_stand_enclave_nbc", *parts)
