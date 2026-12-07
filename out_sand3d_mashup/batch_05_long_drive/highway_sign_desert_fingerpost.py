"""Weathered wooden desert crossroads fingerpost with 3 directional mileage boards (1150x620x2360 mm)."""
import sand3d as s3d

PINE = ("pine", "#8A6C48")
BOARD_A = ("painted_metal", "#CFC6B2")
BOARD_B = ("pine", "#A68960")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("post", 125, 125, 2360), *PINE))
    # 3 directional boards pointing different azimuths
    parts.append(s3d.at(s3d.material(s3d.box("dir_1", 780, 30, 145), *BOARD_A), x=320, y=-75, z=2120))
    parts.append(s3d.at(s3d.material(s3d.box("dir_2", 740, 30, 145), *BOARD_B), x=-290, y=75, z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("dir_3", 680, 30, 145), *BOARD_A), x=40, y=280, z=1680, rz=82))
    asm = s3d.assembly("highway_sign_desert_fingerpost", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
