"""Retro glazed ceramic tabletop tree with eighteen colored peg lights."""
import math
import sand3d as s3d

WIDTH = 190
DEPTH = 190
HEIGHT = 340
IVORY = ("ceramic", "#faf7f2")
GREEN = ("ceramic", "#15803d")
COLORS = ("#ff3b30", "#34c759", "#007aff", "#ffcc00", "#af52de", "#ff9500")
GLOW = ("light", "#ffe45e")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("flared_ceramic_pedestal", 150, 65, d2=85), *IVORY), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_neck", 70, 35), *GREEN), z=65))
        parts.append(s3d.at(s3d.material(s3d.cone("scalloped_bough_lower", 190, 105, d2=65), *GREEN), z=80))
        parts.append(s3d.at(s3d.material(s3d.cone("scalloped_bough_middle", 140, 100, d2=40), *GREEN), z=160))
        parts.append(s3d.at(s3d.material(s3d.cone("scalloped_bough_upper", 85, 95, d2=12), *GREEN), z=235))
    for i in range(18):
        tier = i // 6
        angle = (i % 6) * 60 + tier * 30
        radius = (72, 50, 28)[tier]
        color = COLORS[i % len(COLORS)]
        parts.append(s3d.at(s3d.material(s3d.box("colored_peg_bulb_%02d" % (i + 1), 12, 12, 18), "light", color), x=int(radius * math.cos(math.radians(angle))), y=int(radius * math.sin(math.radians(angle))), z=(125, 205, 275)[tier]))
    star_profile = s3d.poly([(0, 30), (8, 10), (28, 10), (12, -3), (18, -24), (0, -12), (-18, -24), (-12, -3), (-28, 10), (-8, 10)])
    parts.append(s3d.at(s3d.material(s3d.extrude("glowing_star_topper", star_profile, 12), *GLOW), z=310, rx=90))
    return s3d.assembly("xmas_tree_ceramic_lighted_50s", *parts)
