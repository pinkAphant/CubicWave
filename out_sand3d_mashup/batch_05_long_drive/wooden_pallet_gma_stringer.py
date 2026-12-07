"""North American GMA 48x40 3-stringer wooden shipping pallet with 7 top deck slats (1220x1016x135 mm)."""
import sand3d as s3d

PINE = ("pine", "#9A7A54")
WEATHER = ("pine", "#7D6446")


def build():
    parts = []
    # 3 full-length 2x4 stringers
    for sy in (-470, 0, 470):
        parts.append(s3d.at(s3d.material(s3d.box(f"stringer_{sy}", 1220, 48, 92), *WEATHER), y=sy, z=20))
    # 5 bottom slats + 7 top slats
    for sx in (-540, -270, 0, 270, 540):
        parts.append(s3d.at(s3d.material(s3d.box(f"bslat_{sx}", 115, 1016, 20), *WEATHER), x=sx, z=0))
    for i in range(7):
        sx = -540 + i * 180
        parts.append(s3d.at(s3d.material(s3d.box(f"tslat_{i}", 130, 1016, 22), *PINE), x=sx, z=112))
    asm = s3d.assembly("wooden_pallet_gma_stringer", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
