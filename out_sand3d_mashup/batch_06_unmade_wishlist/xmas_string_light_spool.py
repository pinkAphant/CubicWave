"""Wooden cord reel wound with holiday string lights and glowing C9 bulbs (220x160x220 mm)."""
import math
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
WIRE = ("rubber", "#1E4228")
RED = ("light", "#FF3B3B")
GREEN = ("light", "#3BFF5C")
YELLOW = ("light", "#FFE14D")
BLUE = ("light", "#3B9EFF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_flange_l", 200, 14), *OAK), x=-60, z=100, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_flange_r", 200, 14), *OAK), x=60, z=100, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_core", 125, 110), *WIRE), x=-55, z=100, ry=90))
    bulbs = [RED, GREEN, YELLOW, BLUE]
    with s3d.facets(8):
        for i in range(8):
            ang = i * (2 * math.pi / 8)
            bx = -36 + (i % 4) * 24
            by = 72 * math.cos(ang)
            bz = 100 + 72 * math.sin(ang)
            parts.append(s3d.at(s3d.material(s3d.sphere(f"c9_bulb_{i}", 22), *bulbs[i % 4]), x=bx, y=by, z=bz))
    return s3d.assembly("xmas_string_light_spool", *parts)
