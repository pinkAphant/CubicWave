"""Improvised ammo-can wood-burning tent stove on folding legs with tall flue pipe (420x240x860 mm)."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4A563C")
PIPE = ("steel", "#45484C")


def build():
    parts = []
    for sx in (-165, 165):
        for sy in (-95, 95):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 18, 18, 130), *PIPE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("firebox", 390, 210, 235), *OLIVE), z=130))
    parts.append(s3d.at(s3d.material(s3d.box("front_door", 18, 165, 175), *PIPE), x=-202, z=155))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flue_pipe", 76, 495), *PIPE), x=115, z=365))
    asm = s3d.assembly("camping_stove_ammocan_tent", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
