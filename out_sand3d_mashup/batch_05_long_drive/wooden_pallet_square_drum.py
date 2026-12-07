"""Compact square 800x800 mm wooden drum-shipping pallet with corner blocks (800x800x145 mm)."""
import sand3d as s3d

PINE = ("pine", "#90704A")
BLUE_PAINT = ("painted_metal", "#385A7C")


def build():
    parts = []
    for sy in (-330, 330):
        parts.append(s3d.at(s3d.material(s3d.box(f"run_{sy}", 800, 130, 24), *PINE), y=sy, z=0))
    for sx in (-330, 330):
        for sy in (-330, 330):
            parts.append(s3d.at(s3d.material(s3d.box(f"blk_{sx}_{sy}", 135, 135, 95), *BLUE_PAINT), x=sx, y=sy, z=24))
    for sy in (-320, -160, 0, 160, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"deck_{sy}", 800, 130, 26), *PINE), y=sy, z=119))
    asm = s3d.assembly("wooden_pallet_square_drum", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
