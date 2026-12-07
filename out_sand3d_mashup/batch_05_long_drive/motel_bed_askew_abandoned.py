"""Abandoned desert motel bed with askew skewed mattress and pillow slipped off the edge (1420x2120x960 mm)."""
import sand3d as s3d

RUST = ("steel", "#68422B")
BOX = ("fabric", "#8E8474")
MAT = ("fabric", "#C4B9A2")
PILLOW = ("fabric", "#D4CCC0")


def build():
    parts = []
    for sx in (-620, 620):
        for sy in (-920, 920):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 165), *RUST), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("headboard", 1380, 48, 960), *RUST), y=980, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("box_spring", 1340, 1920, 200), *BOX), z=165))
    # Skewed mattress slid diagonally off the box spring
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("askew_mat", 1320, 1900, 210), *MAT), 26), x=85, y=-65, z=365, rz=11))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("pillow", 560, 360, 110), *PILLOW), 30), x=-120, y=580, z=570, rz=-18))
    asm = s3d.assembly("motel_bed_askew_abandoned", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
