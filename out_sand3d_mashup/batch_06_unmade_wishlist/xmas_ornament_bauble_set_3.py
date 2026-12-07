"""Velvet-lined presentation tray with three ornate holiday glass baubles (240x100x85 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
VELVET = ("velvet", "#7A161C")
RED = ("glossy_plastic", "#D42626")
GREEN = ("glossy_plastic", "#1E783B")
GOLD = ("brass", "#E0B43E")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("tray_box", 240, 96, 26), *WALNUT), 3),
        s3d.at(s3d.material(s3d.box("velvet_pad", 224, 80, 8), *VELVET), z=22),
    ]
    with s3d.facets(10):
        for i, (bx, mat) in enumerate(((-70, RED), (0, GOLD), (70, GREEN))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"ornament_{i}", 54), *mat), x=bx, z=24))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_{i}", 18, 14), *GOLD), x=bx, z=74))
    return s3d.assembly("xmas_ornament_bauble_set_3", *parts)
