"""Weathered olive-steel bunkhouse double-decker bunk bed with side access ladder and two pads (1040x2040x1780 mm)."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C5840")
MAT = ("fabric", "#B8AE98")


def build():
    parts = []
    for sx in (-480, 480):
        for sy in (-990, 990):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 48, 48, 1780), *OLIVE), x=sx, y=sy, z=0))
    for bz in (340, 1240):
        for sx in (-480, 480):
            parts.append(s3d.at(s3d.material(s3d.box(f"sr_{bz}_{sx}", 38, 1980, 56), *OLIVE), x=sx, z=bz))
        parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box(f"mat_{bz}", 920, 1900, 155), *MAT), 20), z=bz + 42))
    # Upper bunk safety rail + side ladder
    parts.append(s3d.at(s3d.material(s3d.box("guard_rail", 24, 1320, 34), *OLIVE), x=-490, y=180, z=1560))
    for ly in (-780, -440):
        parts.append(s3d.at(s3d.material(s3d.box(f"lad_v_{ly}", 24, 24, 1520), *OLIVE), x=-515, y=ly, z=0))
    for rz in (280, 580, 880, 1180, 1460):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 20, 340, 20), *OLIVE), x=-515, y=-610, z=rz))
    asm = s3d.assembly("motel_bed_bunkhouse_double", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
