"""Spun-brass travel cigar humidor tube with threaded cap (172x30x30 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D9AC3C")
RING = ("copper", "#B86B38")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tube_body", 26, 132), *BRASS), x=-84, z=14, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tube_ring", 28, 8), *RING), x=48, z=14, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tube_cap", 28, 34), *BRASS), x=56, z=14, ry=90))
    return s3d.assembly("smoke_cigar_tube_brass", *parts)
