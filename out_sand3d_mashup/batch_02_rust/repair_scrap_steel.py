"""Welded scrap-steel repair table with riveted top and tool trough 1560x780x960 mm."""
import sand3d as s3d

STEEL = ("painted_metal", "#4E5962")
FRAME = ("steel", "#363B40")
RUST = ("painted_metal", "#7E432C")
VISE = ("painted_metal", "#A83A2E")


def build():
    parts = []
    for sx in (-715, 715):
        for sy in (-325, 325):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 840), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1450, 670, 34), *STEEL), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1560, 780, 56), *STEEL), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *VISE), x=-620, y=-300, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 56, 130), *VISE), x=-620, y=-430, z=906))
    return s3d.assembly("repair_scrap_steel", *parts)
