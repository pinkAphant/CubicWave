"""Pair of retro plush fuzzy dice on cord seated at z=0."""
import sand3d as s3d

RED = ("velvet", "#c82824")
WHITE = ("plastic", "#eae8e0")
CORD = ("fabric", "#eae8e0")


def build():
    parts = []
    with s3d.facets(8):
        for i, cx in enumerate((-36, 36)):
            parts.append(s3d.at(s3d.material(s3d.box(f"plush_die_{i}", 56, 56, 56), *RED), x=cx, z=0))
            for j, (px, py) in enumerate(((-14, -14), (14, 14))):
                parts.append(s3d.at(s3d.material(s3d.box(f"die_pip_{i}_{j}", 12, 12, 12), *WHITE), x=cx + px, y=py, z=22))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cord_bar", 12, 140), *CORD), x=-70, z=154, ry=90))
        for i, cx in enumerate((-36, 36)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cord_{i}", 10, 100), *CORD), x=cx, z=56))
    return s3d.assembly("cockpit_fuzzy_dice_hanger", *parts)
