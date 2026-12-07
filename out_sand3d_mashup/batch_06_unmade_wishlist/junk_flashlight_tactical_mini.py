"""Knurled black anodized pocket flashlight with bezel crown and side switch (135x34x34 mm)."""
import sand3d as s3d

ALU = ("painted_metal", "#23262C")
BTN = ("rubber", "#D42626")
LENS = ("light", "#EAF6FF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flash_body", 26, 98), *ALU), x=-64, z=17, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("flash_head", 26, 36, 34), *ALU), x=34, z=17, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flash_lens", 28, 3), *LENS), x=68, z=17, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("side_switch", 12, 8, 6), *BTN), x=14, z=28))
    return s3d.assembly("junk_flashlight_tactical_mini", *parts)
