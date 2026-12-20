"""Compact two-tier convenience shopping cart."""
import sand3d as s3d

METAL = ("painted_metal", "#386898")
BASKET = ("plastic", "#d85824")
RUBBER = ("rubber", "#222428")


def _basket(name, w, d, h, x, y, z):
    outer = s3d.at(s3d.material(s3d.box(name, w, d, h), *BASKET), x=x, y=y, z=z)
    return s3d.shell(outer, 12, open="+Z")


def build():
    parts = []
    with s3d.facets(8):
        for i, (x, y) in enumerate(((-220, -320), (220, -320), (-220, 320), (220, 320))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{i}", 80, 36), *RUBBER), x=x - 18, y=y, z=40, ry=90))
            parts.append(s3d.at(s3d.material(s3d.box(f"caster_fork_{i}", 50, 50, 120), *METAL), x=x, y=y, z=80))
            parts.append(s3d.at(s3d.material(s3d.box(f"upright_{i}", 30, 30, 800), *METAL), x=x, y=y, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("lower_chassis", 470, 670, 30), *METAL), z=200))
    parts.append(_basket("lower_basket", 440, 640, 260, 0, 0, 230))
    parts.append(s3d.at(s3d.material(s3d.box("upper_chassis", 470, 670, 30), *METAL), z=620))
    parts.append(_basket("upper_basket", 440, 640, 240, 0, 0, 650))
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar", 520, 36, 36), *METAL), y=320, z=924))
    return s3d.assembly("cart_shopping_double_basket", *parts)
