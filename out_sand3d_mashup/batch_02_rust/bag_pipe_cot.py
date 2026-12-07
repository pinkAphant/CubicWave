"""Folding steel pipe frame survival cot with stretched canvas deck 980x2080x520 mm."""
import sand3d as s3d

PIPE = ("steel", "#4C5258")
CANVAS = ("fabric", "#6A7254")
PILLOW = ("fabric", "#C6BEA8")


def build():
    parts = []
    for sx in (-430, 430):
        for sy in (-820, 0, 820):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 40, 40, 400), *PIPE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rail_l", 42, 2080, 42), *PIPE), x=-430, z=390))
    parts.append(s3d.at(s3d.material(s3d.box("rail_r", 42, 2080, 42), *PIPE), x=430, z=390))
    parts.append(s3d.at(s3d.material(s3d.box("canvas_deck", 860, 2000, 44), *CANVAS), z=400))
    parts.append(s3d.at(s3d.material(s3d.box("pillow", 580, 320, 90), *PILLOW), y=760, z=444))
    return s3d.assembly("bag_pipe_cot", *parts)
