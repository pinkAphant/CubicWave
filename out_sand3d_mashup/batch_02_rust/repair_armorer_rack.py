"""Armorer repair bench with upright weapon cradle and ammo bin 1640x800x1540 mm."""
import sand3d as s3d

WOOD = ("oak", "#8A623C")
FRAME = ("steel", "#3C4046")
PEG = ("painted_metal", "#444E46")
VISE = ("steel", "#4A5058")


def build():
    parts = []
    for sx in (-755, 755):
        for sy in (-335, 335):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 840), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1530, 690, 34), *WOOD), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1640, 800, 56), *WOOD), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *VISE), x=-660, y=-310, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 56, 130), *VISE), x=-660, y=-440, z=906))
    parts.append(s3d.at(s3d.material(s3d.box("peg_post_l", 44, 44, 644), *FRAME), x=-780, y=370, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("peg_post_r", 44, 44, 644), *FRAME), x=780, y=370, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 1580, 28, 564), *PEG), y=374, z=956))
    return s3d.assembly("repair_armorer_rack", *parts)
