"""Roadside rural mailbox anchored in a concrete-filled vintage rusted steel milk can (360x510x1290 mm)."""
import sand3d as s3d

MILKCAN = ("steel", "#784930")
PIPE = ("steel", "#52565A")
BOX_WHT = ("painted_metal", "#CBC5B8")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.material(s3d.cylinder("can_body", 340, 440), *MILKCAN))
        parts.append(s3d.at(s3d.material(s3d.cone("can_shoulder", 340, 130, d2=190), *MILKCAN), z=440))
        parts.append(s3d.at(s3d.material(s3d.cylinder("can_neck", 190, 85), *MILKCAN), z=570))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_pipe", 60, 450), *PIPE), z=630))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mb_arch", 205, 500), *BOX_WHT), y=250, z=1185, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("mb_base", 205, 500, 115), *BOX_WHT), z=1075))
    asm = s3d.assembly("roadside_mailbox_milkcan_base", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
