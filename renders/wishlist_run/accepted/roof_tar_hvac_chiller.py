"""Rooftop industrial concrete_tar hvac chiller seated at z=0."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#A8B0B6")
DARK = ("steel", "#2A2E33")


def build():
    parts = []
    # Skid base frame at z=0
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1800, 1150, 80), *DARK), z=0))
    # Main chiller housing
    parts.append(s3d.at(s3d.material(s3d.box("chiller_body", 1760, 1110, 1520), *TAR), z=80))
    # Galvanized top trim cap
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1800, 1150, 60), *GALV), z=1600))
    # Twin fan shrouds on top
    with s3d.facets(8):
        for idx, fx in enumerate((-440, 440)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fan_shroud_{idx}", 620, 140), *GALV), x=fx, z=1660))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fan_hub_{idx}", 180, 60), *DARK), x=fx, z=1740))
    # Louvered coil panels on front (-Y)
    for i in range(5):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}", 1560, 30, 40), *GALV), y=-565, z=240 + i * 220))
    asm = s3d.assembly("roof_tar_hvac_chiller", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
