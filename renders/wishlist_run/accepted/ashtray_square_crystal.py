"""Faceted square cut-crystal `glass` (#e2f4f8) cigar ashtray seated at z=0 with four wide corner rests and chamfered rim."""
import sand3d as s3d

GLASS = ("glass", "#e2f4f8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crystal_foot", 118, 12), *GLASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("crystal_bowl", 118, 34, d2=142), *GLASS), z=12))
    parts.append(s3d.at(s3d.material(s3d.box("rim_top", 142, 142, 10), *GLASS), z=46))
    return s3d.assembly("ashtray_square_crystal", *parts)
