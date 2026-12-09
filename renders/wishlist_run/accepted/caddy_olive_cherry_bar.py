"""Brushed steel twin-well garnish tray with olive and cherry jars."""
import sand3d as s3d

STEEL = ("steel", "#788088")
GLASS = ("glass", "#d8eef4")
OLIVE = ("leaf", "#5C7A29")
CHERRY = ("glossy_plastic", "#B81D24")


def build():
    parts = []
    tray = s3d.at(s3d.material(s3d.box("garnish_tray", 240, 120, 12), *STEEL), z=0)
    parts.append(tray)
    for i, (x, fill, mat) in enumerate(((-60, OLIVE, "olive"), (60, CHERRY, "cherry"))):
        with s3d.facets(8):
            jar = s3d.at(s3d.material(s3d.cylinder(f"garnish_jar_{i}", 76, 84), *GLASS), x=x, z=12)
            contents = s3d.at(s3d.material(s3d.cylinder(f"garnish_contents_{i}", 64, 56), *fill), x=x, z=12)
            parts.extend((jar, contents))
    return s3d.assembly("caddy_olive_cherry_bar", *parts)
