"""Compact travel personal wand massager with satin handle and rose-gold accent ring (64x64x195 mm)."""
import sand3d as s3d

BODY = ("rubber", "#7B3F8C")
GOLD = ("copper", "#D98E73")
HEAD = ("rubber", "#9B59B6")
BASE = ("plastic", "#23252A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("mini_dock", 58, 16), *BASE))
        parts.append(s3d.at(s3d.material(s3d.cone("mini_handle", 30, 118, 36), *BODY), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rose_gold_ring", 38, 10), *GOLD), z=130))
        parts.append(s3d.at(s3d.material(s3d.sphere("mini_head", 48), *HEAD), z=142))
    parts.append(s3d.at(s3d.material(s3d.box("mini_btn", 10, 6, 12), *GOLD), y=-17, z=84))
    return s3d.assembly("nightstand_wand_massager_mini", *parts)
