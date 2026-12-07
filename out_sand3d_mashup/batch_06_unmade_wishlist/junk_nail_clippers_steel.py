"""Brushed-steel lever nail clippers with fold-out file arm and pivot pin (85x18x22 mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CAD0")
CHROME = ("chrome", "#E0E4EA")


def build():
    parts = [
        s3d.material(s3d.box("lower_jaw", 76, 15, 4), *STEEL),
        s3d.at(s3d.material(s3d.box("upper_jaw", 76, 15, 4), *STEEL), z=10, ry=5),
        s3d.at(s3d.material(s3d.box("lever_arm", 72, 13, 3), *CHROME), x=4, z=16, ry=-6),
        s3d.at(s3d.material(s3d.box("file_arm", 56, 11, 2), *STEEL), x=24, z=6, rz=18),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pivot_pin", 5, 18), *CHROME), x=-26, z=0))
    return s3d.assembly("junk_nail_clippers_steel", *parts)
