"""Two-tier frosted celebration cake on pedestal stand with lit candles."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F6F2E8")
PINK = ("snow", "#F28AB2")
WHITE = ("snow", "#F6F6F2")
FLAME = ("light", "#FFAA2B")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_foot", 140, 16), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_stem", 44, 64), *CERAMIC), z=16))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_plate", 260, 16), *CERAMIC), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_tier_1", 220, 76), *PINK), z=96))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_tier_2", 150, 64), *WHITE), z=172))
        for i in range(6):
            import math
            ang = i * 60
            rad = 52
            cx = int(round(rad * math.cos(math.radians(ang))))
            cy = int(round(rad * math.sin(math.radians(ang))))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_{i}", 10, 24), *WHITE), x=cx, y=cy, z=236))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{i}", 8, 12, d2=2), *FLAME), x=cx, y=cy, z=260))
    return s3d.assembly("food_birthday_cake_candles_3tier", *parts)
