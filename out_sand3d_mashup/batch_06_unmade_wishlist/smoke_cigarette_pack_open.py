"""Flip-top hard cigarette pack with open lid and five filter cigarettes peeking out (58x36x108 mm)."""
import sand3d as s3d

PACK = ("fabric", "#C92424")
WHITE = ("fabric", "#F6F5F0")
FOIL = ("aluminium", "#D8DEE6")
FILTER = ("oak", "#D49B58")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("pack_lower", 56, 24, 68), *PACK), 2),
        s3d.at(s3d.material(s3d.box("pack_foil", 52, 20, 14), *FOIL), z=66),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("pack_lid_open", 56, 24, 24), *WHITE), 2), y=12, z=74, rx=-42),
    ]
    with s3d.facets(8):
        for i, cx in enumerate((-16, -8, 0, 8, 16)):
            cz = 72 + (i % 2) * 6
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cig_{i}", 7, 26), *FILTER), x=cx, y=-2, z=cz))
    return s3d.assembly("smoke_cigarette_pack_open", *parts)
