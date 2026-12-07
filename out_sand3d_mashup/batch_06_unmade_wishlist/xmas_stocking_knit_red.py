"""Knit red Christmas stocking with white fleece cuff on display peg (180x70x360 mm)."""
import sand3d as s3d

RED = ("fabric", "#B81D24")
FLEECE = ("snow", "#F4F2EC")
GOLD = ("brass", "#D9AE3E")
WOOD = ("oak", "#6E4728")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("peg_base", 120, 80, 18), *WOOD), 3),
        s3d.at(s3d.material(s3d.box("peg_post", 22, 22, 340), *WOOD), y=24, z=18),
        s3d.at(s3d.material(s3d.box("peg_hook", 22, 52, 20), *GOLD), y=-6, z=336),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("stocking_leg", 110, 44, 210), *RED), 10), x=-12, y=-16, z=72),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("stocking_foot", 160, 48, 76), *RED), 14), x=18, y=-16, z=36),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("fleece_cuff", 124, 54, 58), *FLEECE), 10), x=-12, y=-16, z=268),
    ]
    return s3d.assembly("xmas_stocking_knit_red", *parts)
