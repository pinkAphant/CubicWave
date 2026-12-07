"""Footed ornamental cut-glass candy dish filled with colorful wrapped candies (150x150x105 mm)."""
import math
import sand3d as s3d

GLASS = ("glass", "#E6F4FA")
RED = ("glossy_plastic", "#D42626")
GOLD = ("brass", "#E5B83B")
BLUE = ("glossy_plastic", "#2A68C8")


def build():
    parts = []
    with s3d.facets(10):
        prof = s3d.poly([(36, 0), (48, 12), (24, 24), (22, 42), (72, 76), (76, 98), (68, 98), (62, 76), (14, 48), (14, 24), (28, 10), (0, 10), (0, 0)])
        parts.append(s3d.material(s3d.revolve("cutglass_bowl", prof), *GLASS))
    with s3d.facets(8):
        mats = [RED, GOLD, BLUE]
        for i in range(6):
            ang = i * math.pi / 3
            r = 24 if i % 2 == 0 else 12
            parts.append(s3d.at(s3d.material(s3d.sphere(f"candy_{i}", 22), *mats[i % 3]), x=r * math.cos(ang), y=r * math.sin(ang), z=56 + (i % 2) * 14))
    return s3d.assembly("nightstand_candy_dish_cutglass", *parts)
