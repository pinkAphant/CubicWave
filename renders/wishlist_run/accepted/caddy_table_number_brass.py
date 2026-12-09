"""Weighted `brass` (#c9a24b) ring-clip table-number stand seated at z=0 holding a crisp `fabric` (#f4f0e6) numbered card."""
import sand3d as s3d

BRASS = ("brass", "#c9a24b")
FABRIC = ("fabric", "#f4f0e6")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("weighted_base", 68, 12), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stem", 12, 120), *BRASS), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_clip", 24, 10), *BRASS), z=132))
    parts.append(s3d.at(s3d.material(s3d.box("number_card", 84, 10, 64), *FABRIC), z=132))
    return s3d.assembly("caddy_table_number_brass", *parts)
