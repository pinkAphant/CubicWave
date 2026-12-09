"""Raised 4x4 wading snorkel intake with contoured A-pillar duct and louvered ram head."""
import sand3d as s3d

PLASTIC = ("plastic", "#242628")
STEEL = ("brushed_steel", "#9AA0A6")


def build():
    parts = []
    # Base mounting flange seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("snorkel_base_flange", 180, 480, 24), *PLASTIC), x=0, y=0, z=0))
    # Contoured A-pillar duct pipe (10-gon)
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("snorkel_duct_pipe", 110, 920), *PLASTIC), x=0, y=120, z=24))
        # Forward-facing ram head at top
        parts.append(s3d.at(s3d.material(s3d.cylinder("snorkel_ram_head", 140, 180), *PLASTIC), x=0, y=120, z=944, rx=90))
    # Louvered intake slats on ram head
    for lz in (980, 1020, 1060):
        parts.append(s3d.at(s3d.material(s3d.box(f"snorkel_louver_{lz}", 120, 20, 12), *STEEL), x=0, y=-60, z=lz))
    asm = s3d.assembly("mod_4x4_snorkel_intake", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
