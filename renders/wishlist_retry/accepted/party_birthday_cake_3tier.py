"""3-tier frosted confetti birthday cake with lit candles seated at z=0 (280x280x360 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#FAF7F2")
PINK = ("snow", "#FBCFE8")
BLUE = ("snow", "#BAE6FD")
YELLOW = ("snow", "#FEF08A")
FLAME = ("light", "#FFB84D")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_stand", 280, 24), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tier_1", 240, 90), *PINK), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tier_2", 170, 80), *BLUE), z=114))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tier_3", 110, 70), *YELLOW), z=194))
        for i, (cx, cy) in enumerate([(-24, 0), (0, -24), (24, 0), (0, 24), (-16, 16), (16, -16), (0, 0)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_{i}", 10, 56), *PINK), x=cx, y=cy, z=264))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{i}", 10, 40, d2=2), *FLAME), x=cx, y=cy, z=320))
    return s3d.assembly("party_birthday_cake_3tier", *parts)
