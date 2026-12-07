"""Compact 3-outlet desktop power strip with red rocker switch and cord stub (145x55x34 mm)."""
import sand3d as s3d

BODY = ("plastic", "#EAECE8")
DARK = ("plastic", "#2A2E34")
SWITCH = ("light", "#FF4242")
CORD = ("rubber", "#22252A")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("strip_body", 142, 54, 32), *BODY), 3),
        s3d.at(s3d.material(s3d.box("rocker_sw", 18, 14, 8), *SWITCH), x=-48, z=30),
    ]
    for ox in (-12, 22, 54):
        parts.append(s3d.at(s3d.material(s3d.box(f"outlet_{ox}", 24, 24, 4), *DARK), x=ox, z=30))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cord_relief", 14, 22), *CORD), x=-71, z=16, ry=-90))
    return s3d.assembly("junk_extension_brick_3way", *parts)
