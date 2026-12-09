"""Trio of acorn-lid amber glass autumn candles with brass caps."""
import sand3d as s3d

AMBER = ("glass", "#b45309")
FLAME = ("light", "#ffb84d")
BRASS = ("brass", "#8c6d32")

WIDTH = 280
DEPTH = 110
HEIGHT = 155


def build():
    parts = []
    with s3d.facets(8):
        for i, (cx, jh, ch) in enumerate(((-90, 105, 115), (0, 115, 125), (90, 105, 115))):
            jar = s3d.at(s3d.material(s3d.cylinder(f"amber_jar_{i}", 76, ch), *AMBER), x=cx, y=0, z=0)
            parts.append(jar)
            flame = s3d.at(s3d.material(s3d.cone(f"lit_wick_{i}", 18, 24, d2=4), *FLAME), x=cx, y=0, z=jh)
            parts.append(flame)
            cap = s3d.at(s3d.material(s3d.dome(f"acorn_cap_{i}", 76, 22), *BRASS), x=cx, y=0, z=jh + 24)
            parts.append(cap)
    return s3d.assembly("thx_candle_acorn_glass_jars", *parts)
