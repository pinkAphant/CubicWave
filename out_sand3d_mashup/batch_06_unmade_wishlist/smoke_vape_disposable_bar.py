"""Colorful gradient disposable puff bar with silicone mouthpiece and airflow ring (24x24x105 mm)."""
import sand3d as s3d

BODY = ("glossy_plastic", "#FF5983")
CAP = ("plastic", "#23262C")
TIP = ("rubber", "#1E2024")
RING = ("chrome", "#D8DEE6")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("bar_base_ring", 24, 8), *RING))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bar_body", 24, 72), *BODY), z=8))
        parts.append(s3d.at(s3d.material(s3d.cone("bar_shoulder", 24, 12, 16), *CAP), z=80))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("bar_tip", 14, 10, 14), *TIP), 2), z=92))
    return s3d.assembly("smoke_vape_disposable_bar", *parts)
