"""Standing pine wreath adorned with twin brass bells and holly berries (440x110x450 mm)."""
import math
import sand3d as s3d

PINE = ("leaf", "#1F6330")
BRASS = ("brass", "#E0B23C")
RED = ("glossy_plastic", "#D42626")
BASE = ("walnut", "#4E301B")


def build():
    parts = [s3d.chamfer(s3d.material(s3d.box("wreath_plinth", 200, 110, 22), *BASE), 4)]
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("holly_wreath", 400, 76), *PINE), z=235, rx=90))
    with s3d.facets(10):
        for sgn, nm in ((-1, "l"), (1, "r")):
            parts.append(s3d.at(s3d.material(s3d.cone(f"bell_{nm}", 56, 68, 22), *BRASS), x=sgn * 34, y=-24, z=320, ry=sgn * 14))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"clapper_{nm}", 16), *BRASS), x=sgn * 38, y=-24, z=312))
    with s3d.facets(8):
        for i in range(8):
            ang = i * (2 * math.pi / 8)
            parts.append(s3d.at(s3d.material(s3d.sphere(f"berry_{i}", 20), *RED), x=162 * math.cos(ang), y=-38, z=235 + 162 * math.sin(ang)))
    return s3d.assembly("xmas_wreath_gold_bells", *parts)
