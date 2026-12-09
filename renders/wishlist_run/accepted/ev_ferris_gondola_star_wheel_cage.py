"""Retro midway barred spinner cage gondola with hand-cranked center wheel and dual bench seats."""
import sand3d as s3d

STEEL = ("steel", "#E8B820")
DARK = ("painted_metal", "#22262C")
ACC = ("painted_metal", "#D6342C")
WOOD = ("oak", "#8C5A34")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    # Suspended barred spinner cage gondola seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("cage_floor", 1200, 1100, 60), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cage_roof", 1240, 1140, 60), *ACC), z=1790))
    for sx in (-580, 580):
        for sy in (-530, 530):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 44, 44, 1740), *STEEL), x=sx, y=sy, z=50))
    for sy in (-530, 530):
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_f_{sy}", 1120, 24, 24), *DARK), y=sy, z=920))
    for sx in (-580, 580):
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_r_{sx}", 24, 1020, 24), *DARK), x=sx, z=920))
    # Dual bench seats inside cage
    parts.append(s3d.at(s3d.material(s3d.box("bench_f", 1040, 260, 80), *WOOD), y=-340, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("bench_r", 1040, 260, 80), *WOOD), y=340, z=420))
    # Hand-cranked center wheel
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("crank_wheel", 320, 32), *ACC), y=-560, z=1120, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_hub", 80, 60), *DARK), y=-540, z=1120, rx=90))
    return s3d.assembly("ev_ferris_gondola_star_wheel_cage", *parts)
