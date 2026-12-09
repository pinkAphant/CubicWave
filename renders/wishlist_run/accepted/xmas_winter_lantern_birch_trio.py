"""Trio of birch-bark glass hurricane candle lanterns."""
import sand3d as s3d

GLASS = ("glass", "#e6f4f8")
BIRCH = ("birch", "#e6dfd3")
LIGHT = ("light", "#ffb84d")
WAX = ("snow", "#f4f2ec")


def build():
    parts = []
    with s3d.facets(8):
        for i, (x, h) in enumerate(((-140, 220), (0, 280), (140, 220))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lantern_base_{i}", 120, 16), *BIRCH), x=x, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lantern_glass_{i}", 104, h), *GLASS), x=x, z=16))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pillar_candle_{i}", 48, 100), *WAX), x=x, z=16))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_flame_{i}", 24, 42), *LIGHT), x=x, z=116))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lantern_cap_{i}", 120, 16), *BIRCH), x=x, z=16 + h))
    return s3d.assembly("xmas_winter_lantern_birch_trio", *parts)
