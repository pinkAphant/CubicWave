"""Rooftop industrial copper_patina hvac chiller seated at z=0."""
import sand3d as s3d

COPPER = ("copper", "#499B88")
BRONZE = ("copper", "#7A5430")
DARK = ("steel", "#26282C")


def build():
    parts = []
    # Skid base frame at z=0
    skid = s3d.at(s3d.material(s3d.box("chiller_skid_base", 1150, 1800, 80), *DARK), z=0)
    parts.append(skid)

    # Main chiller housing
    housing = s3d.at(s3d.material(s3d.box("chiller_housing", 1100, 1720, 620), *COPPER), z=80)
    parts.append(housing)

    # Twin top fan shrouds + blades
    with s3d.facets(8):
        for idx, fy in enumerate((-440, 440)):
            shroud = s3d.at(s3d.material(s3d.cylinder(f"fan_shroud_{idx}", 520, 180), *BRONZE), x=0, y=fy, z=700)
            hub = s3d.at(s3d.material(s3d.cylinder(f"fan_hub_{idx}", 140, 100), *DARK), x=0, y=fy, z=880)
            parts.extend([shroud, hub])

    # Side louvered coil grilles
    for idx, lx in enumerate((-565, 565)):
        louver = s3d.at(s3d.material(s3d.box(f"coil_louver_{idx}", 40, 1480, 460), *BRONZE), x=lx, z=140)
        parts.append(louver)

    return s3d.assembly("roof_cop_hvac_chiller", *parts)
