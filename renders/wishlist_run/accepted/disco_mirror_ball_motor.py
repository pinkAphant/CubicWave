"""Ceiling-ready steel rotator motor housing suspending a faceted chrome disco mirror ball."""
import sand3d as s3d

STEEL = ("steel", "#383D43")
CHROME = ("chrome", "#D8E0E8")


def build():
    parts = []
    with s3d.facets(8):
        # Ceiling flange seated at z=0
        flange = s3d.at(s3d.material(s3d.cylinder("ceiling_flange", 140, 24), *STEEL), z=0)
        # Motor housing cylinder
        motor = s3d.at(s3d.material(s3d.cylinder("motor_housing", 110, 120), *STEEL), z=24)
        # Suspension stem
        stem = s3d.at(s3d.material(s3d.cylinder("suspension_stem", 24, 100), *STEEL), z=144)
        # Faceted chrome disco mirror ball (360 mm diameter, z=244..604)
        ball = s3d.at(s3d.material(s3d.sphere("mirror_ball", 360), *CHROME), z=244)
        parts.extend([flange, motor, stem, ball])
    return s3d.assembly("disco_mirror_ball_motor", *parts)
