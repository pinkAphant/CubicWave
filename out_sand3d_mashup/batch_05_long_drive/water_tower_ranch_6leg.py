"""Low 6-leg angle-iron ranch water tower with open-top riveted galvanized tank (2200x2200x3150 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#989EA4")
RUST = ("steel", "#6D4128")
WATER = ("water", "#4D7C82")


def build():
    parts = []
    import math
    for i in range(6):
        ang = math.radians(i * 60)
        lx, ly = math.cos(ang) * 860, math.sin(ang) * 860
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 95, 95, 1750), *RUST), x=lx, y=ly, z=0, rz=i * 60))
    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.cylinder("platform", 2050, 80), *RUST), z=1750))
        tank = s3d.at(s3d.material(s3d.tube("open_tank", 1920, 1820, 1320), *GALV), z=1830)
        parts.append(tank)
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_fill", 1810, 1120), *WATER), z=1840))
        parts.append(s3d.at(s3d.material(s3d.cylinder("outlet_pipe", 110, 1830), *RUST), x=320, z=0))
    asm = s3d.assembly("water_tower_ranch_6leg", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
