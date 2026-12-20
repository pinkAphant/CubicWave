"""Drum-mounted glass bottle pulverizer with conical hopper and motor."""
import sand3d as s3d

PAINTED_METAL = ("painted_metal", "#385A70")
STEEL = ("steel", "#52565C")
RUBBER = ("rubber", "#222426")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_barrel", 620, 680), *PAINTED_METAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_rim", 636, 36), *STEEL), z=660))
        parts.append(s3d.at(s3d.material(s3d.cone("conical_hopper", 520, 320, d2=140), *STEEL), z=680))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_neck", 140, 120), *STEEL), z=1000))
        parts.append(s3d.at(s3d.material(s3d.cylinder("motor_body", 180, 260), *STEEL), x=220, z=420, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("safety_flap_chute", 220, 24, 180), *RUBBER), x=-220, z=820, ry=25))
    return s3d.assembly("recycler_glass_bottle_pulverizer", *parts)
