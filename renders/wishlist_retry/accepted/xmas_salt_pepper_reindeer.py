"""Kissing reindeer ceramic salt and pepper shaker pair."""
import sand3d as s3d

BROWN = ("ceramic", "#8B5A2B")
RED = ("velvet", "#C92A2A")
NOSE = ("glossy_plastic", "#D42626")


def build():
    parts = []
    with s3d.facets(8):
        for side, x in [("left", -40), ("right", 40)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"deer_body_{side}", 70, 58), *BROWN), x=x, z=0))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"deer_head_{side}", 48), *BROWN), x=x, y=-12, z=48))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"velvet_bow_{side}", 22), *RED), x=x, y=-28, z=42))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"magnetic_nose_{side}", 12), *NOSE), x=x, y=-34, z=62))
    return s3d.assembly("xmas_salt_pepper_reindeer", *parts)
