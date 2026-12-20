"""Soft-pack `fabric` (#2c588c) cigarette packet seated at z=0 with torn foil top corner and two `fabric` (#f2eee4) filter cigarettes peeking out."""
import sand3d as s3d

PACK = ("fabric", "#2C588C")
FOIL = ("fabric", "#D8DEE6")
FILTER = ("fabric", "#F2EEE4")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("soft_pack_body", 56, 22, 72), *PACK), 3),
        s3d.at(s3d.material(s3d.box("torn_foil_corner", 22, 12, 12), *FOIL), x=-12, y=0, z=72, ry=12),
    ]
    with s3d.facets(8):
        for i, x in enumerate((4, 16)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"filter_cigarette_{i}", 8, 24), *FILTER), x=x, y=0, z=68))
    return s3d.assembly("cig_pack_soft_crushed", *parts)
