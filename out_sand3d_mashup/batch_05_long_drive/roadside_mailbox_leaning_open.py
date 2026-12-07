"""Bent leaning roadside mailbox on rusted galvanized pipe with hanging open front door (260x660x1240 mm)."""
import sand3d as s3d

RUST_PIPE = ("steel", "#6E432A")
BOX_BLU = ("painted_metal", "#3C5C74")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pipe_post", 64, 1080), *RUST_PIPE), z=0, ry=9))
        parts.append(s3d.at(s3d.material(s3d.cylinder("box_arch", 205, 490), *BOX_BLU), x=165, y=245, z=1145, rx=90, ry=9))
    parts.append(s3d.at(s3d.material(s3d.box("box_base", 205, 490, 115), *BOX_BLU), x=165, z=1040, ry=9))
    # Hanging open front door flap
    parts.append(s3d.at(s3d.material(s3d.box("open_flap", 200, 16, 210), *BOX_BLU), x=165, y=-260, z=850, rx=-16))
    asm = s3d.assembly("roadside_mailbox_leaning_open", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
