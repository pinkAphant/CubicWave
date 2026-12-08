"""Retro bowling alley ball return rack with 3 marbleized bowling balls and 3 maple pins."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
RUBBER = ("rubber", "#1E2024")
BALL_RED = ("glossy_plastic", "#D42626")
BALL_BLUE = ("glossy_plastic", "#2A68C8")
BALL_PURPLE = ("glossy_plastic", "#9B59B6")
BIRCH = ("birch", "#F6F2E8")
PIN_RED = ("glossy_plastic", "#D42626")


def build():
    parts = []
    # Steel tubular rack base (680 x 360 x 24 at z=0)
    rack_base = s3d.at(s3d.material(s3d.box("rack_base_frame", 680, 360, 24), *STEEL), z=0)
    parts.append(rack_base)

    # 3 cradle arches supporting bowling balls
    with s3d.facets(8):
        for i, (bx, bmat) in enumerate(((-220, BALL_RED), (0, BALL_BLUE), (220, BALL_PURPLE))):
            cradle = s3d.at(s3d.material(s3d.torus(f"ball_cradle_{i}", 140, 18), *STEEL), x=bx, y=0, z=120)
            ball = s3d.at(s3d.material(s3d.sphere(f"bowling_ball_{i}", 180), *bmat), x=bx, y=0, z=110)
            parts.extend([cradle, ball])

    # 3 maple bowling pins on rear rack bar
    rear_bar = s3d.at(s3d.material(s3d.box("rear_pin_bar", 640, 24, 24), *STEEL), y=140, z=24)
    parts.append(rear_bar)
    with s3d.facets(8):
        for i, px in enumerate((-200, 0, 200)):
            pin_base = s3d.at(s3d.material(s3d.cylinder(f"pin_base_{i}", 76, 140), *BIRCH), x=px, y=140, z=48)
            pin_neck = s3d.at(s3d.material(s3d.cone(f"pin_neck_{i}", 76, 180, d2=36), *BIRCH), x=px, y=140, z=188)
            pin_collar = s3d.at(s3d.material(s3d.cylinder(f"pin_collar_{i}", 44, 24), *PIN_RED), x=px, y=140, z=368)
            pin_head = s3d.at(s3d.material(s3d.sphere(f"pin_head_{i}", 56), *BIRCH), x=px, y=140, z=392)
            parts.extend([pin_base, pin_neck, pin_collar, pin_head])

    return s3d.assembly("hobby_bowling_ball_pins_rack", *parts)
