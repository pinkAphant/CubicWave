"""Retro bowling alley ball return rack with 3 marbleized balls and 3 maple pins."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
BALL_RED = ("glossy_plastic", "#D42626")
BALL_BLUE = ("glossy_plastic", "#2A68C8")
BALL_PURPLE = ("glossy_plastic", "#9B59B6")
BIRCH = ("birch", "#F6F2E8")
PIN_RED = ("glossy_plastic", "#C82824")


def build():
    parts = []
    # Steel tubular rack frame (680 x 360 x 620)
    for sx in (-320, 320):
        for sy in (-160, 160):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 28, 28, 592), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 668, 348, 24), *STEEL), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("upper_rail", 668, 28, 28), *STEEL), y=160, z=592))

    # 3 marbleized bowling balls resting on lower_shelf (z=204)
    with s3d.facets(8):
        for i, (bx, mat) in enumerate(((-200, BALL_RED), (0, BALL_BLUE), (200, BALL_PURPLE))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"ball_{i}", 216), *mat), x=bx, y=-20, z=204))

    # 3 maple red-necked bowling pins on upper shelf
    with s3d.facets(6):
        for i, px in enumerate((-180, 0, 180)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pin_base_{i}", 96, 220), *BIRCH), x=px, y=40, z=204))
            parts.append(s3d.at(s3d.material(s3d.cone(f"pin_neck_{i}", 96, 120, d2=48), *PIN_RED), x=px, y=40, z=424))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pin_head_{i}", 56), *BIRCH), x=px, y=40, z=544))

    return s3d.assembly("hobby_bowling_ball_pins_rack", *parts)
