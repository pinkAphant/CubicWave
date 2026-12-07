"""Weighted brass mantel stocking holder topped with stylized reindeer (120x100x210 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D8AC3C")
IRON = ("steel", "#282C32")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("weighted_base", 110, 90, 26), *IRON), 4),
        s3d.at(s3d.material(s3d.box("hook_lip", 22, 36, 14), *BRASS), y=-54, z=10),
        s3d.at(s3d.material(s3d.box("hook_tip", 22, 12, 28), *BRASS), y=-66, z=10),
        s3d.at(s3d.material(s3d.box("deer_legs_f", 24, 18, 56), *BRASS), x=-24, z=26),
        s3d.at(s3d.material(s3d.box("deer_legs_b", 24, 18, 56), *BRASS), x=24, z=26),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("deer_body", 76, 30, 34), *BRASS), 6), z=76),
        s3d.at(s3d.material(s3d.box("deer_neck", 22, 22, 52), *BRASS), x=-26, z=104, ry=-18),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("deer_head", 38, 22, 22), *BRASS), 5), x=-36, z=148),
        s3d.at(s3d.material(s3d.box("antler_l", 8, 8, 44), *BRASS), x=-26, y=-10, z=166, rx=22),
        s3d.at(s3d.material(s3d.box("antler_r", 8, 8, 44), *BRASS), x=-26, y=10, z=166, rx=-22),
    ]
    return s3d.assembly("xmas_stocking_holder_reindeer", *parts)
