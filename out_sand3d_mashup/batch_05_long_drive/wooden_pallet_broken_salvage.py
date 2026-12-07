"""Battered broken roadside wooden pallet missing one slat with a loose skewed plank (1240x860x155 mm)."""
import sand3d as s3d

GREY_WOOD = ("pine", "#827462")
PINE = ("pine", "#987A56")


def build():
    parts = []
    for sy in (-330, 0, 330):
        parts.append(s3d.at(s3d.material(s3d.box(f"run_{sy}", 1180, 110, 22), *GREY_WOOD), y=sy, z=0))
    for sx in (-510, 0, 510):
        for sy in (-330, 0, 330):
            parts.append(s3d.at(s3d.material(s3d.box(f"blk_{sx}_{sy}", 135, 110, 82), *GREY_WOOD), x=sx, y=sy, z=22))
    # Only 3 intact slats + 1 half-broken stub + 1 skewed loose plank
    for sy in (-330, 0, 330):
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_{sy}", 1180, 125, 22), *PINE), y=sy, z=104))
    parts.append(s3d.at(s3d.material(s3d.box("broken_stub", 540, 120, 22), *GREY_WOOD), x=-320, y=-165, z=104))
    parts.append(s3d.at(s3d.material(s3d.box("loose_plank", 1120, 120, 22), *PINE), x=40, y=190, z=126, rz=14))
    asm = s3d.assembly("wooden_pallet_broken_salvage", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
