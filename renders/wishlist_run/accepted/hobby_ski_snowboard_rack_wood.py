"""Freestanding pine lodge ski and snowboard rack holding skis, poles, and a board."""
import sand3d as s3d

PINE = ("pine", "#B58352")
SKIS_RED = ("glossy_plastic", "#D42626")
SKIS_BLUE = ("glossy_plastic", "#2A68C8")
BOARD = ("plastic", "#FFCA3A")
POLE = ("brushed_steel", "#B8C0C8")
RUBBER = ("rubber", "#22252A")

WIDTH = 760
DEPTH = 420
HEIGHT = 1280


def build():
    parts = []
    # Pine slotted frame (760 x 420 x 1280)
    for side, sx in [("left", -360), ("right", 360)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{side}", 40, 40, 1280), *PINE), x=sx, y=180, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_foot_{side}", 40, 420, 40), *PINE), x=sx, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_top_bar", 760, 40, 40), *PINE), y=180, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("rack_mid_bar", 720, 36, 36), *PINE), y=180, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("rack_bot_bar", 720, 36, 36), *PINE), y=180, z=120))

    # Two pairs of alpine skis leaning against the back bar
    for i, (sx, mat) in enumerate([(-220, SKIS_RED), (-120, SKIS_RED), (20, SKIS_BLUE), (120, SKIS_BLUE)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"ski_{i}", 76, 18, 1220), *mat), x=sx, y=120 - i * 4, z=40, rx=-8))

    # Snowboard standing upright on the right
    parts.append(s3d.at(s3d.material(s3d.box("snowboard", 240, 24, 1480), *BOARD), x=240, y=40, z=40, rx=-6))

    # Ski poles in holder
    with s3d.facets(6):
        for i in range(4):
            px = -300 + i * 24
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pole_{i}", 14, 1180), *POLE), x=px, y=-40, z=40, rx=-4))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pole_basket_{i}", 48, 14), *RUBBER), x=px, y=-120, z=40, rx=-4))

    return s3d.assembly("hobby_ski_snowboard_rack_wood", *parts)
