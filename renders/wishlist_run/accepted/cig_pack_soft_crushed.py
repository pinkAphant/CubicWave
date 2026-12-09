"""Soft-pack `fabric` (#2c588c) cigarette packet seated at z=0 with torn foil top corner and two `fabric` (#f2eee4) filter cigarettes peeking out."""
import sand3d as s3d

PACK = ("fabric", "#2C588C")
FOIL = ("fabric", "#D8DEE6")
FILTER = ("fabric", "#F2EEE4")
TIP = ("fabric", "#C88A48")


def build():
    parts = []
    # Soft pack body (56 x 22 x 76)
    parts.append(s3d.at(s3d.material(s3d.box("pack_body", 56, 22, 76), *PACK), z=0))
    # Torn foil top corner peeking out
    parts.append(s3d.at(s3d.material(s3d.box("foil_corner", 24, 14, 10), *FOIL), x=12, z=74))
    # Two filter cigarettes peeking out
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cig_1", 8, 14), *FILTER), x=-12, y=-3, z=74))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cig_2", 8, 14), *FILTER), x=-2, y=3, z=74))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cig_tip_1", 8, 4), *TIP), x=-12, y=-3, z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cig_tip_2", 8, 4), *TIP), x=-2, y=3, z=80))
    return s3d.assembly("cig_pack_soft_crushed", *parts)
