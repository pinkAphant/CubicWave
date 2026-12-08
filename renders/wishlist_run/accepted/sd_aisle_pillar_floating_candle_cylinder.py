"""Floating-candle glass hurricane aisle pillar with brass base and water fill."""
import sand3d as s3d

BRASS = ("brass", "#D4A23E")
GLASS = ("glass", "#E2F2F6")
WATER = ("water", "#D2EEF6")
CERAMIC = ("ceramic", "#F8F4EC")
FLAME = ("light", "#FFBC58")

WIDTH = 260
HEIGHT = 780


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("brass_disk_base", 260, 24), *BRASS), z=0)
        water = s3d.at(s3d.material(s3d.cylinder("water_fill", 224, 120), *WATER), z=24)
        glass = s3d.at(s3d.material(s3d.tube("clear_glass_cylinder", 248, 224, 720), *GLASS), z=24)
        parts.extend([base, water, glass])

    with s3d.facets(6):
        for i, (cx, cy, cz, ch) in enumerate([
            (0, 0, 220, 180),
            (-48, 28, 340, 140),
            (48, -28, 420, 120),
        ]):
            candle = s3d.at(s3d.material(s3d.cylinder(f"floating_candle_{i}", 48, ch), *CERAMIC), x=cx, y=cy, z=cz)
            flame = s3d.at(s3d.material(s3d.cone(f"candle_flame_{i}", 20, 36), *FLAME), x=cx, y=cy, z=cz + ch)
            parts.extend([candle, flame])

    return s3d.assembly("sd_aisle_pillar_floating_candle_cylinder", *parts)
