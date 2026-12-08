"""Expedition roof basket with spare wheel and four front lamps."""
import sand3d as s3d

STEEL = ("steel", "#2a2e34")
RUBBER = ("rubber", "#1e2024")
LAMP = ("light", "#ffe88a")


def build():
    parts = []
    for sx in (-640, 640):
        for sy in (-820, 820):
            parts.append(s3d.at(s3d.material(s3d.box(f"basket_post_{sx}_{sy}", 24, 24, 220), *STEEL), x=sx, y=sy, z=0))
    for sy in (-820, 820):
        parts.append(s3d.at(s3d.material(s3d.box(f"basket_rail_{sy}", 1320, 24, 24), *STEEL), y=sy, z=220))
    for sx in (-640, 640):
        parts.append(s3d.at(s3d.material(s3d.box(f"basket_side_{sx}", 24, 1680, 24), *STEEL), x=sx, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("basket_floor", 1280, 1640, 20), *STEEL), z=20))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("spare_tire", 280, 60), *RUBBER), z=240))
        for i, sx in enumerate((-480, -160, 160, 480)):
            parts.append(s3d.at(s3d.material(s3d.box(f"front_lamp_{i}", 120, 24, 80), *LAMP), x=sx, y=-840, z=240))
    return s3d.assembly("mod_roof_rack_with_spare", *parts)
