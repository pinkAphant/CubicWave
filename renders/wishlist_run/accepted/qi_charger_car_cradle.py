"""Gravity-clamp desktop Qi phone cradle with ball-joint neck and side grips."""
import sand3d as s3d

PLASTIC = ("plastic", "#262930")
RUBBER = ("rubber", "#353942")
STEEL = ("brushed_steel", "#C4CCD4")


def build():
    parts = []
    # Weighted base (94 x 88 x 24 at z=0)
    base = s3d.at(s3d.material(s3d.box("cradle_base", 94, 88, 24), *PLASTIC), z=0)
    parts.append(base)

    # Ball-joint neck (z=24..64)
    with s3d.facets(8):
        ball = s3d.at(s3d.material(s3d.sphere("neck_ball", 32), *STEEL), z=24)
        parts.append(ball)

    # Backrest plate (z=56..112)
    backrest = s3d.at(s3d.material(s3d.box("backrest_plate", 68, 14, 56), *PLASTIC), y=22, z=56)
    parts.append(backrest)

    # Spring-loaded rubber side grip arms
    for side in (-1, 1):
        arm = s3d.at(s3d.material(s3d.box(f"grip_arm_{side}", 14, 24, 44), *RUBBER), x=side * 38, y=6, z=68)
        parts.append(arm)

    return s3d.assembly("qi_charger_car_cradle", *parts)
