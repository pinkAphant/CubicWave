"""Vault-Tec blue-and-yellow corridor radiation monitor stanchion (440x440x1620mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2B5282")
TRIM = ("painted_metal", "#E0B432")
STEEL = ("steel", "#2A2E34")
CONCRETE = ("concrete", "#787A74")
GLOW = ("light", "#4AFF88")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 440, 440, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stanchion", 160, 160, 1060), *STEEL), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("sensor_head", 340, 260, 340), *BODY), z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("meter_display", 240, 20, 160), *GLOW), y=-134, z=1200))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.dome("strobe_dome", 160, 140), *GLOW), z=1440))
    return s3d.assembly("geiger_stand_vault_post", *parts)
