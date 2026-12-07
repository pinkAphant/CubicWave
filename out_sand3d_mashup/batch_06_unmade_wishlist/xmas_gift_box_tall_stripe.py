"""Tall festive striped gift box with overhanging lid and rosette bow (190x190x340 mm)."""
import sand3d as s3d

GREEN = ("glossy_plastic", "#1E6B3A")
GOLD = ("brass", "#E0B642")
RED = ("fabric", "#D42A2A")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("tall_box_body", 176, 176, 280), *GREEN), 3),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("tall_box_lid", 190, 190, 44), *GOLD), 4), z=260),
        s3d.at(s3d.material(s3d.box("band_x", 194, 28, 306), *RED), z=0),
        s3d.at(s3d.material(s3d.box("band_y", 28, 194, 306), *RED), z=0),
    ]
    with s3d.facets(10):
        for i, rz in enumerate((0, 60, 120)):
            parts.append(s3d.at(s3d.material(s3d.torus(f"rosette_ring_{i}", 74, 14), *RED), z=308, rx=28, rz=rz))
        parts.append(s3d.at(s3d.material(s3d.sphere("rosette_center", 26), *RED), z=304))
    return s3d.assembly("xmas_gift_box_tall_stripe", *parts)
