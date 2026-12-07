"""Makeshift repair table built from salvaged metal door on sawhorses 1720x820x920 mm."""
import sand3d as s3d

TOP = ("painted_metal", "#58686E")
WOOD = ("pine", "#A88052")
IRON = ("steel", "#3E4348")
VISE = ("painted_metal", "#8C3C2A")


def build():
    parts = []
    for sx in (-795, 795):
        for sy in (-345, 345):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 840), *IRON), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1610, 710, 34), *TOP), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1720, 820, 56), *TOP), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *VISE), x=-700, y=-320, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 56, 130), *VISE), x=-700, y=-450, z=906))
    return s3d.assembly("repair_salvage_door", *parts)
