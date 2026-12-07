"""Walnut and brass bar napkin, straw, and cocktail stirrer caddy (240x145x105 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
NAPKIN = ("fabric", "#23262C")
STRAW = ("plastic", "#D42626")
BRASS = ("brass", "#E0B43E")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("caddy_box", 240, 140, 92), *WALNUT), 3),
        s3d.at(s3d.material(s3d.box("napkin_stack", 120, 118, 56), *NAPKIN), x=-52, z=48),
        s3d.at(s3d.material(s3d.box("brass_divider", 6, 124, 96), *BRASS), x=16, z=6),
    ]
    with s3d.facets(8):
        for i, sx in enumerate((42, 62, 82)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"straw_bundle_{i}", 12, 118), *STRAW), x=sx, z=14))
    return s3d.assembly("lounge_bar_caddy_napkin", *parts)
