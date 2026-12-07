"""Folding tubular aluminum and olive-canvas desert camp cot with 3 X-leg struts (740x1940x440 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#A8AEB4")
CANVAS = ("fabric", "#6E7454")


def build():
    parts = []
    # 3 X-leg folding aluminum strut pairs
    for sy in (-720, 0, 720):
        parts.append(s3d.at(s3d.material(s3d.box(f"xa_{sy}", 28, 28, 560), *ALU), y=sy, z=0, ry=42))
        parts.append(s3d.at(s3d.material(s3d.box(f"xb_{sy}", 28, 28, 560), *ALU), y=sy, z=0, ry=-42))
    # Side rails + taut canvas sleeping deck
    for sx in (-345, 345):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{sx}", 34, 1940, 34), *ALU), x=sx, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("canvas_deck", 690, 1880, 18), *CANVAS), z=418))
    asm = s3d.assembly("motel_bed_folding_cot", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
