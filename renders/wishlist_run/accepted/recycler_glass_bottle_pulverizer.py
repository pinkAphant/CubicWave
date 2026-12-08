"""Drum-mounted glass bottle pulverizer with conical hopper and side motor."""
import sand3d as s3d

BARREL = ("painted_metal", "#385A70")
STEEL = ("steel", "#52565C")
RUBBER = ("rubber", "#222426")

WIDTH = 620
DEPTH = 620
HEIGHT = 1180


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_barrel", 420, 620), *BARREL), x=-60, z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("flail_hopper", 420, 340, d2=120), *STEEL), x=-60, z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_neck", 120, 120), *STEEL), x=-60, z=960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("motor_body", 180, 240), *STEEL), x=190, z=420, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("safety_flap_chute", 220, 24, 260), *RUBBER), x=-60, y=-220, z=760, rx=24))
    return s3d.assembly("recycler_glass_bottle_pulverizer", *parts)
