"""Rust iron-frame hospital salvage bed with headboard and folded blanket 1120x2160x960 mm."""
import sand3d as s3d

FRAME = ("painted_metal", "#4C565E")
MATT = ("fabric", "#B8B09C")
BLANKET = ("fabric", "#526874")
PILLOW = ("fabric", "#DDD6C6")


def build():
    parts = []
    for sx in (-520, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"head_post_{sx}", 48, 48, 960), *FRAME), x=sx, y=1040, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_post_{sx}", 48, 48, 680), *FRAME), x=sx, y=-1040, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("head_rail", 1080, 40, 44), *FRAME), y=1040, z=910))
    parts.append(s3d.at(s3d.material(s3d.box("foot_rail", 1080, 40, 44), *FRAME), y=-1040, z=630))
    parts.append(s3d.at(s3d.material(s3d.box("bed_deck", 1060, 2080, 56), *FRAME), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("mattress", 1020, 2020, 200), *MATT), z=396))
    parts.append(s3d.at(s3d.material(s3d.box("blanket", 1040, 1100, 44), *BLANKET), y=-380, z=596))
    parts.append(s3d.at(s3d.material(s3d.box("pillow", 660, 340, 110), *PILLOW), y=780, z=596))
    return s3d.assembly("bag_spring_frame_bed", *parts)
