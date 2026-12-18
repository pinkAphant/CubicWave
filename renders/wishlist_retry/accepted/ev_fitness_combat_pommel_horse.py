"""Stylized low-poly fitness combat (pommel horse) seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
LEATHER = ("leather", "#8A4E2C")
CHROME = ("chrome", "#C4CCD4")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pedestal_foot_{sx}", 220, 40), *STEEL), x=sx * 560, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pedestal_post_{sx}", 90, 820), *STEEL), x=sx * 560, z=40))
        parts.append(s3d.at(s3d.material(s3d.box("horse_body", 1200, 340, 260), *LEATHER), z=860))
        parts.append(s3d.at(s3d.material(s3d.box("pommel_bar", 120, 420, 30), *CHROME), z=1120))
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"handle_{sy}", 240, 30, 30), *CHROME), y=sy * 210, z=1120))
    return s3d.assembly("ev_fitness_combat_pommel_horse", *parts)
