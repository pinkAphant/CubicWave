"""Weathered concrete-pier desert water tank with steel access ladder and safety cage (2150x2150x4100 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#A6A092")
TANK_WHT = ("painted_metal", "#C8C2B4")
STEEL = ("steel", "#5A5E64")


def build():
    parts = []
    # 4 heavy concrete piers
    for sx in (-620, 620):
        for sy in (-620, 620):
            parts.append(s3d.at(s3d.material(s3d.box(f"pier_{sx}_{sy}", 340, 340, 1950), *CONCRETE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("slab", 1980, 1980, 180), *CONCRETE), z=1950))
    with s3d.facets(20):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank", 1760, 1750), *TANK_WHT), z=2130))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hatch", 380, 140), *STEEL), x=420, z=3880))
        # Safety cage hoops on ladder
        for cz in (1600, 2200, 2800, 3400):
            parts.append(s3d.at(s3d.material(s3d.torus(f"cage_{cz}", 520, 24), *STEEL), y=-1080, z=cz))
    for lx in (-160, 160):
        parts.append(s3d.at(s3d.material(s3d.box(f"lrail_{lx}", 28, 28, 3920), *STEEL), x=lx, y=-1020, z=0))
    asm = s3d.assembly("water_tower_concrete_pier", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
