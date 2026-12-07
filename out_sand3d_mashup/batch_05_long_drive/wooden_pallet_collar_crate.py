"""Wooden shipping pallet topped with an open-top hinged plank collar crate (1200x800x560 mm)."""
import sand3d as s3d

PINE = ("pine", "#967650")
STEEL = ("steel", "#52565C")


def build():
    parts = []
    for sx in (-520, 0, 520):
        for sy in (-330, 0, 330):
            parts.append(s3d.at(s3d.material(s3d.box(f"blk_{sx}_{sy}", 135, 110, 110), *PINE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("deck", 1200, 800, 28), *PINE), z=110))
    # Two stacked collar walls with galvanized corner hinges
    for cz in (138, 348):
        parts.append(s3d.at(s3d.material(s3d.box(f"cf_{cz}", 1200, 24, 195), *PINE), y=-388, z=cz))
        parts.append(s3d.at(s3d.material(s3d.box(f"cb_{cz}", 1200, 24, 195), *PINE), y=388, z=cz))
        parts.append(s3d.at(s3d.material(s3d.box(f"cl_{cz}", 24, 760, 195), *PINE), x=-588, z=cz))
        parts.append(s3d.at(s3d.material(s3d.box(f"cr_{cz}", 24, 760, 195), *PINE), x=588, z=cz))
    for sx in (-592, 592):
        for sy in (-392, 392):
            parts.append(s3d.at(s3d.material(s3d.box(f"hinge_{sx}_{sy}", 34, 34, 415), *STEEL), x=sx, y=sy, z=138))
    asm = s3d.assembly("wooden_pallet_collar_crate", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
