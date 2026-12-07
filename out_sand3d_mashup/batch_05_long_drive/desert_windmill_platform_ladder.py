"""Tall desert windmill with mid-tower plank service platform and steel access ladder (1500x1650x3950 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#9AA0A6")
PINE = ("pine", "#8F6F4A")
RUST = ("steel", "#6D3F26")


def build():
    parts = []
    for sx, ry in ((-420, 5), (420, -5)):
        for sy, rx in ((-420, -5), (420, 5)):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 3380), *GALV), x=sx, y=sy, z=0, rx=rx, ry=ry))
    # Mid-tower timber maintenance deck + guardrail
    parts.append(s3d.at(s3d.material(s3d.box("service_deck", 960, 960, 52), *PINE), z=2100))
    for sy in (-460, 460):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_y_{sy}", 960, 26, 26), *RUST), y=sy, z=2680))
    # Steel ladder up front face
    for lx in (-160, 160):
        parts.append(s3d.at(s3d.material(s3d.box(f"lad_rail_{lx}", 24, 24, 2950), *RUST), x=lx, y=-440, z=0, rx=-5))
    for rz in range(280, 2850, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 320, 20, 20), *RUST), y=-440 + int(rz * 0.085), z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("head", 175, 290, 185), *RUST), z=3360))
    for i in range(12):
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 110, 16, 510), *GALV), y=-215, z=3450, ry=i * 30))
    parts.append(s3d.at(s3d.material(s3d.box("tail", 18, 560, 420), *RUST), y=820, z=3250))
    asm = s3d.assembly("desert_windmill_platform_ladder", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
