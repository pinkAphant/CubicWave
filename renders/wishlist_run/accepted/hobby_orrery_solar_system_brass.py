"""Mechanical brass solar-system orrery model with 5 planet arms."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
BRASS = ("brass", "#D9AC3C")
SUN_LIGHT = ("light", "#FFD43B")
PLANETS = [
    ("mercury", ("glossy_plastic", "#8C8C8C"), 28, 12),
    ("venus", ("glossy_plastic", "#D49A5A"), 48, 16),
    ("earth", ("glossy_plastic", "#3B82C4"), 72, 18),
    ("mars", ("glossy_plastic", "#C44B3B"), 96, 14),
    ("jupiter", ("glossy_plastic", "#C49A6C"), 124, 28),
]


def build():
    parts = []
    with s3d.facets(8):
        # Walnut gear plinth seated at z=0
        plinth = s3d.at(s3d.material(s3d.cylinder("orrery_plinth", 280, 36), *WALNUT), z=0)
        parts.append(plinth)

        # Central brass pedestal column
        pedestal = s3d.at(s3d.material(s3d.cylinder("orrery_pedestal", 36, 110), *BRASS), z=36)
        parts.append(pedestal)

        # Glowing sun sphere
        sun = s3d.at(s3d.material(s3d.sphere("sun_sphere", 56), *SUN_LIGHT), z=146)
        parts.append(sun)

        # 5 concentric brass arms carrying colored planet beads
        for idx, (name, mat, dia, arm_len) in enumerate(PLANETS):
            angle = idx * 72
            arm_z = 100 + idx * 12
            arm = s3d.at(
                s3d.material(s3d.box(f"orrery_arm_{name}", arm_len, 10, 10), *BRASS),
                x=0,
                y=0,
                z=arm_z,
                rz=angle,
            )
            import math
            rad = math.radians(angle)
            px = int(round(arm_len * math.cos(rad)))
            py = int(round(arm_len * math.sin(rad)))
            planet = s3d.at(
                s3d.material(s3d.sphere(f"planet_{name}", dia), *mat),
                x=px,
                y=py,
                z=arm_z + 10,
            )
            parts.extend([arm, planet])

    return s3d.assembly("hobby_orrery_solar_system_brass", *parts)
