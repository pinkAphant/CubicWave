"""Stripped rusted steel motel bedframe without mattress exposing criss-cross wire springs (980x1980x940 mm)."""
import sand3d as s3d

RUST = ("steel", "#704228")
WIRE = ("steel", "#585C60")


def build():
    parts = []
    for sx in (-470, 470):
        parts.append(s3d.at(s3d.material(s3d.box(f"hp_{sx}", 40, 40, 940), *RUST), x=sx, y=970, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"fp_{sx}", 40, 40, 640), *RUST), x=sx, y=-970, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{sx}", 40, 1960, 52), *RUST), x=sx, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("h_bar", 980, 40, 40), *RUST), y=970, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("f_bar", 980, 40, 40), *RUST), y=-970, z=600))
    # Exposed criss-cross link spring lattice
    for sy in range(-840, 841, 210):
        parts.append(s3d.at(s3d.material(s3d.box(f"sp_x_{sy}", 920, 16, 12), *WIRE), y=sy, z=340))
    for sx in (-300, -100, 100, 300):
        parts.append(s3d.at(s3d.material(s3d.box(f"sp_y_{sx}", 16, 1900, 12), *WIRE), x=sx, z=348))
    asm = s3d.assembly("motel_bed_stripped_springs", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
