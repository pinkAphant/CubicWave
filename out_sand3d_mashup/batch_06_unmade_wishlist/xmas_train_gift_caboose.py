"""Matching festive holiday toy train caboose loaded with wrapped gifts (240x105x150 mm)."""
import sand3d as s3d

RED = ("painted_metal", "#C92424")
GREEN = ("painted_metal", "#1F6B38")
GOLD = ("brass", "#E0B43E")
BLACK = ("painted_metal", "#22252A")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("cab_chassis", 220, 86, 20), *BLACK), 3),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("cab_deck", 200, 84, 34), *GREEN), 3), z=40),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("gift_1", 62, 62, 54), *RED), 3), x=-48, z=74),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("gift_2", 56, 56, 68), *GOLD), 3), x=32, z=74),
    ]
    with s3d.facets(10):
        for i, (wx, wy) in enumerate(((-66, -46), (-66, 46), (66, -46), (66, 46))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"c_wheel_{i}", 42, 14), *GOLD), x=wx, y=wy - 7, z=21, rx=90))
    return s3d.assembly("xmas_train_gift_caboose", *parts)
