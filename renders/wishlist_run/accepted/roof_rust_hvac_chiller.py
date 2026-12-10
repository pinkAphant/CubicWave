"""Rusted industrial rooftop HVAC chiller with twin fan shrouds."""
import sand3d as s3d

RUST = ("steel", "#8A432B")
SLATE = ("painted_metal", "#4F565E")
DARK = ("steel", "#2A2E33")


def build():
    skid = s3d.at(s3d.material(s3d.box("chiller_skid_base", 1150, 1800, 120), *DARK), z=0)
    body = s3d.at(s3d.material(s3d.box("chiller_main_body", 1080, 1720, 1280), *SLATE), z=120)
    top_cap = s3d.at(s3d.material(s3d.box("chiller_top_cap", 1120, 1760, 60), *RUST), z=1400)

    parts = [skid, body, top_cap]
    with s3d.facets(8):
        for i, fy in enumerate((-420, 420)):
            shroud = s3d.at(s3d.material(s3d.cylinder(f"fan_shroud_{i}", 620, 180), *RUST), x=0, y=fy, z=1460)
            hub = s3d.at(s3d.material(s3d.cylinder(f"fan_hub_{i}", 160, 140), *DARK), x=0, y=fy, z=1640)
            parts.extend([shroud, hub])

    for i in range(6):
        louver = s3d.at(s3d.material(s3d.box(f"coil_louver_{i}", 1040, 40, 40), *RUST), x=0, y=-880, z=320 + i * 160)
        parts.append(louver)

    return s3d.assembly("roof_rust_hvac_chiller", *parts)
