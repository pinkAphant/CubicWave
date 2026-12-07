"""Evergreen pine torus wreath with red berries, pinecones, and velvet bow (480x110x490 mm)."""
import math
import sand3d as s3d

PINE = ("leaf", "#1C5A2B")
RED = ("velvet", "#C41E24")
BROWN = ("bark", "#5C3A21")
STAND = ("steel", "#2C3036")


def build():
    parts = [
        s3d.material(s3d.box("wreath_easel_base", 180, 120, 16), *STAND),
    ]
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("pine_wreath", 440, 88), *PINE), z=264, rx=90))
    with s3d.facets(8):
        for i in range(10):
            ang = i * (2 * math.pi / 10)
            x0 = 175 * math.cos(ang)
            z0 = 264 + 175 * math.sin(ang)
            mat = RED if i % 2 == 0 else BROWN
            parts.append(s3d.at(s3d.material(s3d.sphere(f"wreath_trim_{i}", 26), *mat), x=x0, y=-42, z=z0))
        parts.append(s3d.at(s3d.material(s3d.sphere("bow_center", 34), *RED), y=-48, z=70))
        parts.append(s3d.at(s3d.material(s3d.torus("bow_wing_l", 70, 16), *RED), x=-36, y=-52, z=76, rx=90, ry=15))
        parts.append(s3d.at(s3d.material(s3d.torus("bow_wing_r", 70, 16), *RED), x=36, y=-52, z=76, rx=90, ry=-15))
    return s3d.assembly("xmas_wreath_pine_bow", *parts)
