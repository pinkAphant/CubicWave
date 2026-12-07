"""Salvaged striped spring mattress on cinderblock risers 1180x2060x480 mm."""
import sand3d as s3d

BLOCK = ("concrete", "#7D8082")
MATT = ("fabric", "#C6BFA8")
STRIPE = ("fabric", "#7A8C96")
PILLOW = ("fabric", "#DDD6C4")


def build():
    parts = []
    for sx in (-430, 430):
        for sy in (-810, 810):
            parts.append(s3d.at(s3d.material(s3d.box(f"block_{sx}_{sy}", 220, 380, 190), *BLOCK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mattress", 1180, 2060, 210), *MATT), z=190))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_band", 1184, 620, 214), *STRIPE), y=-240, z=190))
    parts.append(s3d.at(s3d.material(s3d.box("pillow", 680, 360, 100), *PILLOW), y=750, z=400))
    return s3d.assembly("bag_mattress_salvage", *parts)
