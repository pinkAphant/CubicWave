"""Compact two-tier convenience shopping cart seated at z=0."""
import sand3d as s3d

METAL = ("painted_metal", "#386898")
BASKET = ("plastic", "#D85824")
RUBBER = ("rubber", "#222428")


def _basket(name, w, d, h, x, y, z):
    outer = s3d.at(s3d.material(s3d.box(name, w, d, h), *BASKET), x=x, y=y, z=z)
    inner = s3d.at(s3d.box(f"{name}_cavity", w - 24, d - 24, h), x=x, y=y, z=z + 12)
    return s3d.cut(outer, inner)


def build():
    parts = []
    with s3d.facets(10):
        for i, (x, y) in enumerate(((-220, -350), (220, -350), (-220, 350), (220, 350))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{i}", 80, 36), *RUBBER), x=x - 18, y=y, z=40, ry=90))
            parts.append(s3d.at(s3d.material(s3d.box(f"caster_fork_{i}", 50, 50, 60), *METAL), x=x, y=y, z=60))
    for i, x in enumerate((-220, 220)):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{i}", 30, 760, 30), *METAL), x=x, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"rear_post_{i}", 30, 30, 800), *METAL), x=x, y=360, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"front_post_{i}", 30, 30, 620), *METAL), x=x, y=-360, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("lower_cross_rail", 470, 30, 30), *METAL), y=360, z=120))
    parts.append(_basket("lower_basket", 440, 620, 220, 0, 0, 150))
    parts.append(s3d.at(s3d.material(s3d.box("upper_basket_floor", 440, 620, 20), *BASKET), z=620))
    parts.append(_basket("upper_basket", 440, 620, 220, 0, 0, 640))
    parts.append(s3d.at(s3d.material(s3d.box("handle_crossbar", 470, 30, 30), *METAL), y=360, z=920))
    return s3d.assembly("cart_shopping_double_basket", *parts)
