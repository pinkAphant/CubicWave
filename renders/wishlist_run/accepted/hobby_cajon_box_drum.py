"""Birch-plywood flamenco cajon box drum with rubber feet: 300x300x480 mm."""
import sand3d as s3d

BIRCH = ("birch", "#D9BA8C")
WALNUT = ("walnut", "#5A3820")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(8):
        for i, (fx, fy) in enumerate(((-110, -110), (110, -110), (-110, 110), (110, 110))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("rubber_foot_%d" % i, 40, 20), *RUBBER), x=fx, y=fy, z=0))
    body = s3d.at(s3d.material(s3d.box("walnut_resonant_box", 280, 280, 420), *WALNUT), z=20)
    parts.append(body)
    tapa = s3d.at(s3d.material(s3d.box("birch_front_tapa", 280, 20, 440), *BIRCH), y=-140, z=20)
    parts.append(tapa)
    with s3d.facets(8):
        hole = s3d.at(s3d.material(s3d.cylinder("rear_soundhole", 120, 12), *RUBBER), y=140, z=230, rx=90)
        parts.append(hole)
    return s3d.assembly("hobby_cajon_box_drum", *parts)
