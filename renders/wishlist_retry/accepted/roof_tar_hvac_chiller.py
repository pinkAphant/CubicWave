"""Rooftop industrial concrete_tar hvac chiller seated at z=0: tarred concrete (#525457) and galvanized trim (#a8b0b6) industrial rooftop HVAC chiller unit with twin fan shrouds, louvered coils, and skid base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#a8b0b6")
DARK = ("steel", "#2b2e33")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("skid_base", 1800, 1200, 100), *DARK))
    parts.append(s3d.at(s3d.material(s3d.box("chiller_body", 1760, 1160, 860), *TAR), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 1800, 1200, 60), *GALV), z=960))
    with s3d.facets(8):
        for i, fx in enumerate((-450, 450)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fan_shroud_{i}", 520, 180), *GALV), x=fx, z=1020))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fan_hub_{i}", 160, 120), *DARK), x=fx, z=1200))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"coil_louver_{i}", 1680, 40, 60), *GALV), y=-600, z=220 + i * 180))
    return s3d.assembly("roof_tar_hvac_chiller", *parts)
