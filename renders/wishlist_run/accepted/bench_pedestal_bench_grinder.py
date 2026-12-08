"""Cast-iron pedestal dual-wheel grinder seated at z=0."""
import sand3d as s3d

STAND = ("painted_metal", "#464A50")
MOTOR = ("painted_metal", "#2E5896")
WHEEL = ("rock", "#787A76")
SHIELD = ("glass", "#D8EEF4")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("grinder_base", 380, 40), *STAND), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grinder_column", 120, 860), *STAND), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grinder_motor", 220, 280), *MOTOR), z=900))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grinder_wheel_l", 160, 40), *WHEEL), x=-190, z=1040, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grinder_wheel_r", 160, 40), *WHEEL), x=150, z=1040, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("eye_shield_l", 12, 140, 120), *SHIELD), x=-140, z=1020))
        parts.append(s3d.at(s3d.material(s3d.box("eye_shield_r", 12, 140, 120), *SHIELD), x=140, z=1020))
    return s3d.assembly("bench_pedestal_bench_grinder", *parts)
