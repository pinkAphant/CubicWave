"""Horizontal 200L oil drum seated on a welded steel dispensing cradle with brass tap (940x640x980 mm)."""
import sand3d as s3d

DRUM_GRN = ("painted_metal", "#385E44")
CRADLE = ("steel", "#3A3E42")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    # Welded steel dispensing stand
    for sx in (-360, 360):
        for sy in (-270, 270):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 420), *CRADLE), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"saddle_{sx}", 44, 580, 44), *CRADLE), x=sx, z=390))
    parts.append(s3d.at(s3d.material(s3d.box("tie_l", 760, 36, 36), *CRADLE), y=-270, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("tie_r", 760, 36, 36), *CRADLE), y=270, z=140))
    # Horizontal drum + brass spigot
    with s3d.facets(22):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum", 572, 875), *DRUM_GRN), x=-438, z=695, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spigot_pipe", 32, 95), *BRASS), x=435, z=540, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spigot_drop", 28, 65), *BRASS), x=518, z=485))
    asm = s3d.assembly("oil_drum_dispensing_cradle", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
