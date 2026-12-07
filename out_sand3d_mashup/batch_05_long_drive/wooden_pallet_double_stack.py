"""Pair of weathered wooden pallets stacked two-high with slight rotational offset (1260x880x285 mm)."""
import sand3d as s3d

WOOD_A = ("pine", "#94744E")
WOOD_B = ("pine", "#7E6446")


def build():
    parts = []
    for idx, (bz, rot, mat) in enumerate(((0, 0, WOOD_A), (142, 6, WOOD_B))):
        for sx in (-510, 0, 510):
            for sy in (-320, 0, 320):
                parts.append(s3d.at(s3d.material(s3d.box(f"b_{idx}_{sx}_{sy}", 135, 110, 95), *mat), x=sx, y=sy, z=bz, rz=rot))
        for sy in (-320, -160, 0, 160, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"t_{idx}_{sy}", 1180, 120, 24), *mat), y=sy, z=bz + 118, rz=rot))
            parts.append(s3d.at(s3d.material(s3d.box(f"r_{idx}_{sy}", 1180, 95, 22), *mat), y=sy, z=bz + 95, rz=rot))
    asm = s3d.assembly("wooden_pallet_double_stack", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
