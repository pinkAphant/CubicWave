"""Upright diagnostic full-body bio-scanner booth (1140x1100x2280mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D2D6D2")
TRIM = ("painted_metal", "#2C5878")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F4FA")
GLOW = ("light", "#58EAFF")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_base", 1140, 260), *TRIM), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_tube", 912, 1660), *GLASS), z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("inner_glow_core", 273, 1600), *GLOW), z=280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_crown", 1140, 220), *TRIM), z=1920))
        parts.append(s3d.at(s3d.material(s3d.dome("top_cap", 980, 140), *BODY), z=2140))
    parts.append(s3d.at(s3d.material(s3d.box("rear_spine", 360, 280, 2000), *BODY), y=410, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("console_panel", 320, 120, 420), *STEEL), x=490, y=-180, z=980))
    return s3d.assembly("medical_pod_bioscanner", *parts)
