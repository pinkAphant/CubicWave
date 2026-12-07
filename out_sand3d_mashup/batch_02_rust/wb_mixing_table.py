"""Rust alchemy & gunpowder mixing table with mortar bowls, flasks, and scales 1520x780x1380 mm."""
import sand3d as s3d

WOOD = ("oak", "#8E643C")
FRAME = ("steel", "#3C4147")
GLASS = ("glass", "#CDECF2")
LIQUID = ("light", "#E8A838")
BOWL = ("rock", "#6E6D6A")


def build():
    parts = []
    for sx in (-690, 690):
        for sy in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 74, 74, 840), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1400, 660, 36), *WOOD), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1520, 780, 60), *WOOD), z=840))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("mortar_bowl", 180, 180, d2=280), *BOWL), x=-320, y=-40, z=900))
        for fx in (120, 300, 480):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{fx}", 120, 280), *GLASS), x=fx, y=80, z=900))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chem_{fx}", 104, 140), *LIQUID), x=fx, y=80, z=910))
    return s3d.assembly("wb_mixing_table", *parts)
