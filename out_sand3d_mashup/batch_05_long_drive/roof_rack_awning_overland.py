"""Overland aluminum roof rack with rolled tan canvas desert awning bag on side rail (1380x1650x220 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#9DA4AA")
CANVAS = ("fabric", "#B89D70")
BLACK = ("rubber", "#222426")


def build():
    parts = []
    for sx in (-590, 590):
        for sy in (-620, 0, 620):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 24, 38, 100), *BLACK), x=sx, y=sy, z=0))
    for sx in (-600, 600):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{sx}", 28, 1620, 34), *ALU), x=sx, z=98))
    for cy in range(-720, 721, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"plank_{cy}", 1180, 56, 20), *ALU), y=cy, z=104))
    # Rolled canvas desert awning mounted along right rail
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("awning_bag", 115, 1640, 115), *CANVAS), 24), x=668, z=100))
    for sy in (-580, 0, 580):
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_{sy}", 122, 26, 122), *BLACK), x=668, y=sy, z=98))
    asm = s3d.assembly("roof_rack_awning_overland", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
