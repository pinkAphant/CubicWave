"""Tarot & Candle Reading Stand 620x440x820 mm seated at z=0: walnut tripod table draped in velvet cloth, fanned parchment tarot cards, and brass candlestick (s3d.facets(8))."""
import math
import sand3d as s3d

WALNUT = ("walnut", "#4E301E")
VELVET = ("velvet", "#282448")
BRASS = ("brass", "#C99A3B")
PARCH = ("fabric", "#EFE3C8")
FLAME = ("light", "#FFB84D")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            ang = math.radians(i * 120)
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{i}", 44, 620), *WALNUT),
                                x=170 * math.cos(ang), y=170 * math.sin(ang), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("table_top", 620, 40), *WALNUT), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("velvet_cloth", 560, 16), *VELVET), z=660))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candlestick_base", 110, 24), *BRASS), x=170, y=60, z=676))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candlestick_stem", 30, 120), *BRASS), x=170, y=60, z=700))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candlestick_cup", 60, 20), *BRASS), x=170, y=60, z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candle", 26, 90), *PARCH), x=170, y=60, z=730))
        parts.append(s3d.at(s3d.material(s3d.cone("flame", 18, 34, d2=4), *FLAME), x=170, y=60, z=820))
    # fanned tarot cards
    for i in range(5):
        parts.append(s3d.at(s3d.material(s3d.box(f"tarot_card_{i}", 90, 150, 10), *PARCH),
                            x=-120 + i * 60, y=-40, z=676, rz=-15 + i * 8))
    return s3d.assembly("apothecary_tarot_candle_stand", *parts)
