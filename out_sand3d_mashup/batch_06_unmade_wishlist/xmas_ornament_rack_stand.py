"""Curved brass ornament display stand holding three hanging glass baubles (220x160x340 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D9AC3C")
RED = ("glossy_plastic", "#D42626")
GOLD = ("glossy_plastic", "#E5B83B")
BLUE = ("glossy_plastic", "#2A68C8")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("stand_base", 150, 18), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_post", 14, 305), *BRASS), x=45, z=18))
    parts.append(s3d.at(s3d.material(s3d.box("arm_top", 140, 12, 12), *BRASS), x=-15, z=316))
    parts.append(s3d.at(s3d.material(s3d.box("arm_mid", 110, 12, 12), *BRASS), x=-5, y=28, z=240, rz=24))
    parts.append(s3d.at(s3d.material(s3d.box("arm_low", 100, 12, 12), *BRASS), x=-5, y=-28, z=185, rz=-24))
    with s3d.facets(8):
        for nm, bx, by, bz, mat in (("a", -75, 0, 235, RED), ("b", -48, 48, 165, GOLD), ("c", -44, -48, 115, BLUE)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wire_{nm}", 3, 42), *BRASS), x=bx, y=by, z=bz + 42))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bauble_{nm}", 48), *mat), x=bx, y=by, z=bz))
    return s3d.assembly("xmas_ornament_rack_stand", *parts)
