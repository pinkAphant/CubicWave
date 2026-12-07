"""Heavy-duty close-boarded industrial oak pallet with thick perimeter runners (1200x1000x165 mm)."""
import sand3d as s3d

OAK = ("oak", "#7C5A38")


def build():
    parts = []
    for sy in (-435, 0, 435):
        parts.append(s3d.at(s3d.material(s3d.box(f"bot_{sy}", 1200, 130, 28), *OAK), y=sy, z=0))
    for sx in (-510, 0, 510):
        for sy in (-435, 0, 435):
            parts.append(s3d.at(s3d.material(s3d.box(f"blk_{sx}_{sy}", 165, 130, 105), *OAK), x=sx, y=sy, z=28))
    for i in range(6):
        sy = -425 + i * 170
        parts.append(s3d.at(s3d.material(s3d.box(f"deck_{i}", 1200, 152, 32), *OAK), y=sy, z=133))
    asm = s3d.assembly("wooden_pallet_heavy_industrial", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
