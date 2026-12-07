"""German wooden Christmas pyramid carousel with 4 candles and top fan blades (220x220x340 mm)."""
import math
import sand3d as s3d

PINE = ("pine", "#C6935A")
RED = ("painted_metal", "#B82222")
WHITE = ("snow", "#F8F6F0")
FLAME = ("light", "#FFAA2B")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("py_base", 180, 22), *PINE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turntable", 120, 14), *RED), z=26))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spindle", 14, 290), *PINE), z=22))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hub", 34, 24), *PINE), z=308))
    for i in range(4):
        ang = i * math.pi / 2
        cx = 76 * math.cos(ang)
        cy = 76 * math.sin(ang)
        parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_{i}", 14, 64), *WHITE), x=cx, y=cy, z=22))
        parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{i}", 10, 18, 0), *FLAME), x=cx, y=cy, z=86))
        parts.append(s3d.at(s3d.material(s3d.box(f"fan_blade_{i}", 76, 26, 6), *PINE), x=54 * math.cos(ang), y=54 * math.sin(ang), z=318, rx=22, rz=math.degrees(ang)))
    return s3d.assembly("xmas_candle_carousel_pyramid", *parts)
