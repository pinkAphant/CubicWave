"""Retro biomedical dialysis & peristaltic pump tower with twin roller pumps and glowing alarm bar."""
import sand3d as s3d

BODY = ("painted_metal", "#C6BFB0")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#D8EEF4")
ALARM = ("light", "#FFAA22")
DARK = ("steel", "#2A2E34")

W, D, H = 540, 540, 1480


def build():
    parts = []
    # Rolling pedestal base (540 x 540 x 760)
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 540, 540, 760), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_trim", 552, 552, 36), *DARK), z=724))

    # Twin chrome peristaltic roller pumps on front face
    with s3d.facets(12):
        for px in (-140, 140):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pump_housing_{px}", 140, 110), *CHROME), x=px, y=-270, z=420, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pump_roller_{px}", 64, 120), *DARK), x=px, y=-270, z=420, rx=90))

    # Vertical glass dialyzer column on top
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("dialyzer_base", 220, 60), *CHROME), z=760))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dialyzer_glass", 180, 480), *GLASS), z=820))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dialyzer_cap", 220, 60), *CHROME), z=1300))

    # Glowing amber alarm bar on top
    parts.append(s3d.at(s3d.material(s3d.box("alarm_bar", 320, 80, 120), *ALARM), z=1360))

    return s3d.assembly("cryo_dialysis_pump_tower", *parts)
