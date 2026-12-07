"""Domed upright radiation-scrubbing bio-chamber pod (1220x1220x2360mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4C5E56")
TRIM = ("painted_metal", "#D8A82C")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F4FA")
GLOW = ("light", "#66FF78")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_base", 1220, 260), *TRIM), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_tube", 976, 1740), *GLASS), z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("inner_glow_core", 292, 1680), *GLOW), z=280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_crown", 1220, 220), *TRIM), z=2000))
        parts.append(s3d.at(s3d.material(s3d.dome("top_cap", 1049, 140), *BODY), z=2220))
    parts.append(s3d.at(s3d.material(s3d.box("rear_spine", 360, 280, 2080), *BODY), y=470, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("console_panel", 320, 120, 420), *STEEL), x=530, y=-180, z=980))
    return s3d.assembly("medical_pod_rad_scrubber", *parts)
