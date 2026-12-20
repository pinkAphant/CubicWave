"""Retro biomedical dialysis & peristaltic pump tower."""
import sand3d as s3d

PEDESTAL = ("painted_metal", "#C6BFB0")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#D8EEF4")
ALARM = ("light", "#FFAA22")
DARK = ("steel", "#2A2E34")


def build():
    parts = []
    # Rolling pedestal base at z=0
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 540, 540, 640), *PEDESTAL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_top", 560, 560, 36), *DARK), z=640))

    # Twin chrome peristaltic roller pumps on front face
    with s3d.facets(8):
        for px in (-140, 140):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pump_housing_{px}", 140, 120), *CHROME), x=px, y=-270, z=420, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pump_roller_{px}", 60, 130), *DARK), x=px, y=-275, z=420, rx=90))

    # Vertical glass dialyzer column
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("dialyzer_glass", 180, 620), *GLASS), x=0, y=0, z=676))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dialyzer_cap", 200, 44), *CHROME), x=0, y=0, z=1296))

    # Amber alarm bar on top
    parts.append(s3d.at(s3d.material(s3d.box("alarm_bar", 220, 80, 140), *ALARM), x=0, y=0, z=1340))

    return s3d.assembly("cryo_dialysis_pump_tower", *parts)
