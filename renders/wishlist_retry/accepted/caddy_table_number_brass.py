"""Weighted `brass` (#c9a24b) ring-clip table-number stand seated at z=0 holding a crisp `fabric` (#f4f0e6) numbered card."""
import sand3d as s3d

BRASS = ("brass", "#c9a24b")
FABRIC = ("fabric", "#f4f0e6")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("weighted_base", 84, 68, 12), *BRASS), 3),
        s3d.at(s3d.material(s3d.box("card_clip", 48, 12, 18), *BRASS), y=0, z=12),
        s3d.at(s3d.material(s3d.box("numbered_card", 68, 10, 166), *FABRIC), y=0, z=30),
    ]
    return s3d.assembly("caddy_table_number_brass", *parts)
