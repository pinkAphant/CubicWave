"""Folding rollaway motel guest bed on 4 small rubber casters with thin foam mattress (860x1880x485 mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#8C9298")
FOAM = ("foam", "#D2C9B2")
WHEEL = ("rubber", "#222426")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-380, 380):
            for sy in (-120, 120):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 62, 26), *WHEEL), x=sx, y=sy, z=31, ry=90))
    # Center caster carriage + outer fold-down leg hoops
    for sx in (-400, 400):
        parts.append(s3d.at(s3d.material(s3d.box(f"cl_{sx}", 28, 280, 260), *STEEL), x=sx, z=62))
        for sy in (-780, 780):
            parts.append(s3d.at(s3d.material(s3d.box(f"ol_{sx}_{sy}", 24, 24, 320), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame", 840, 1860, 42), *STEEL), z=310))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("foam_pad", 820, 1820, 135), *FOAM), 18), z=350))
    asm = s3d.assembly("motel_bed_rollaway_caster", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
