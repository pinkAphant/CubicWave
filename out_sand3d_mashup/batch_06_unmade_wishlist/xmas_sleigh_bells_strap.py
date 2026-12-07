"""Coiled leather sleigh-bell strap with five brass jingle bells on stand (160x110x260 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
LEATHER = ("leather", "#6E351B")
BRASS = ("brass", "#E0B43E")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("stand_foot", 130, 100, 18), *WALNUT), 3),
        s3d.at(s3d.material(s3d.box("stand_upright", 22, 22, 225), *WALNUT), y=16, z=18),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("leather_strap", 44, 14, 195), *LEATHER), 3), y=-12, z=48),
    ]
    with s3d.facets(10):
        for i in range(5):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"jingle_bell_{i}", 34), *BRASS), y=-24, z=66 + i * 38))
    return s3d.assembly("xmas_sleigh_bells_strap", *parts)
