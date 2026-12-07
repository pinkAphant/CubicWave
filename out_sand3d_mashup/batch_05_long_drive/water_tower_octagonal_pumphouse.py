"""Octagonal timber-clad desert water tower with enclosed lower pump-house shed (2250x2250x4700 mm)."""
import sand3d as s3d

PINE = ("pine", "#8A6D4C")
DOOR = ("oak", "#5E442A")
ROOF = ("painted_metal", "#4C5852")


def build():
    parts = []
    # Enclosed lower pump-house base
    parts.append(s3d.material(s3d.box("pumphouse", 1720, 1720, 2200), *PINE))
    parts.append(s3d.at(s3d.material(s3d.box("shed_door", 720, 45, 1780), *DOOR), y=-865, z=0))
    # Octagonal upper tank housing (8 facets)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_tank", 2150, 1750), *PINE), z=2200))
        parts.append(s3d.at(s3d.material(s3d.cone("oct_roof", 2420, 750, d2=120), *ROOF), z=3950))
    asm = s3d.assembly("water_tower_octagonal_pumphouse", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
