"""Arched steel floor-to-overhead motor arm suspending a faceted chrome disco mirror ball."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
CHROME = ("chrome", "#E0E6EE")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("rig_base", 260, 40), *STEEL), z=0)
        parts.append(base)

    # Arched floor-to-overhead motor arm (780 x 260 x 2250)
    arm_col = s3d.at(s3d.material(s3d.box("arm_upright", 60, 60, 2190), *STEEL), x=-360, z=40)
    arm_top = s3d.at(s3d.material(s3d.box("arm_overhead", 780, 60, 60), *STEEL), x=0, z=2190)
    motor = s3d.at(s3d.material(s3d.box("motor_housing", 120, 120, 140), *STEEL), x=0, z=2050)
    parts.extend([arm_col, arm_top, motor])

    with s3d.facets(12):
        ball = s3d.at(s3d.material(s3d.sphere("mirror_ball", 550), *CHROME), x=0, z=1500)
        parts.append(ball)

    return s3d.assembly("ev_laser_fx_mirror_ball_rig", *parts)
