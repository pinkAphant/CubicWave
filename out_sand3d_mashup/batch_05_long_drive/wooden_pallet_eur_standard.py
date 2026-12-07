"""Standard weathered EUR 4-way block wooden pallet with 9 blocks and 5 deck boards (1200x800x144 mm)."""
import sand3d as s3d

PINE = ("pine", "#94744E")
DARK = ("oak", "#755838")


def build():
    parts = []
    # 3 bottom runner boards
    for sy in (-330, 0, 330):
        parts.append(s3d.at(s3d.material(s3d.box(f"bot_{sy}", 1200, 120, 22), *DARK), y=sy, z=0))
    # 9 corner/center spacer blocks
    for sx in (-525, 0, 525):
        for sy in (-330, 0, 330):
            parts.append(s3d.at(s3d.material(s3d.box(f"blk_{sx}_{sy}", 145, 115, 78), *PINE), x=sx, y=sy, z=22))
    # 3 transverse stringer boards
    for sx in (-525, 0, 525):
        parts.append(s3d.at(s3d.material(s3d.box(f"str_{sx}", 145, 800, 22), *PINE), x=sx, z=100))
    # 5 top longitudinal deck boards
    for sy in (-330, -165, 0, 165, 330):
        parts.append(s3d.at(s3d.material(s3d.box(f"top_{sy}", 1200, 125, 22), *PINE), y=sy, z=122))
    asm = s3d.assembly("wooden_pallet_eur_standard", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
