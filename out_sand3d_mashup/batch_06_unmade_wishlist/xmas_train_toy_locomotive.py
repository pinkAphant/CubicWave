"""Festive red and green wooden toy train locomotive with smokestack (280x110x170 mm)."""
import sand3d as s3d

RED = ("painted_metal", "#C92424")
GREEN = ("painted_metal", "#1F6B38")
GOLD = ("brass", "#E0B43E")
BLACK = ("painted_metal", "#22252A")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("chassis", 250, 86, 22), *BLACK), 3),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("cab", 86, 86, 110), *RED), 4), x=72, z=44),
        s3d.at(s3d.material(s3d.box("cab_roof", 98, 98, 14), *GOLD), x=72, z=152),
    ]
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler", 76, 145), *GREEN), x=-115, z=82, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("smokestack", 22, 46, 36), *GOLD), x=-85, z=118))
        for i, (wx, wy) in enumerate(((-80, -48), (-80, 48), (0, -48), (0, 48), (80, -48), (80, 48))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{i}", 46, 14), *RED), x=wx, y=wy - 7, z=23, rx=90))
    return s3d.assembly("xmas_train_toy_locomotive", *parts)
