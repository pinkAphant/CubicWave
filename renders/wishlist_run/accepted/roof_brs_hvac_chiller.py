"""Rooftop industrial brass_heritage hvac chiller seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#B88F38")
IRON = ("steel", "#2B2D30")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # Skid base frame at z=0
    skid = s3d.material(s3d.box("chiller_skid_base", 1150, 1800, 120), *IRON)
    parts.append(s3d.at(skid, z=0))

    # Main chiller housing
    housing = s3d.material(s3d.box("chiller_housing", 1080, 1720, 1180), *BRASS)
    parts.append(s3d.at(housing, z=120))

    # Twin top fan shrouds + fan blades
    with s3d.facets(8):
        for idx, fy in enumerate((-440, 440)):
            shroud = s3d.material(s3d.cylinder(f"fan_shroud_{idx}", 520, 220), *IRON)
            parts.append(s3d.at(shroud, x=0, y=fy, z=1300))
            hub = s3d.material(s3d.cylinder(f"fan_hub_{idx}", 140, 120), *COPPER)
            parts.append(s3d.at(hub, x=0, y=fy, z=1520))

    # Side louvered coil grilles
    for idx, lx in enumerate((-555, 555)):
        louver = s3d.material(s3d.box(f"coil_louver_{idx}", 40, 1480, 860), *IRON)
        parts.append(s3d.at(louver, x=lx, z=220))

    return s3d.assembly("roof_brs_hvac_chiller", *parts)
