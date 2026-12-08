import math
import sand3d as s3d

DIAMETER = 280
HEIGHT = 48
CERAMIC = ("ceramic", "#faf7f2")
YOLK = ("plastic", "#fde047")


def build():
    scallops = []
    for i in range(24):
        if i % 6 == 3:
            continue
        a = math.tau * i / 24
        r = 140 if i % 2 == 0 else 132
        scallops.append((round(r * math.cos(a)), round(r * math.sin(a))))
    dish = s3d.extrude("scalloped_ceramic_dish", s3d.poly(scallops), 12)
    with s3d.facets(8):
        basin = s3d.at(s3d.box("twelve_well_basin_tool", 236, 236, 8), z=8)
    dish = s3d.cut(dish, basin)
    parts = [s3d.material(dish, *CERAMIC)]
    for i in range(6):
        divider = s3d.box(f"radial_well_divider_{i}", 150, 10, 24)
        parts.append(s3d.at(s3d.material(divider, *CERAMIC), z=4 + i * 4, rz=i * 30))
    for i in range(12):
        a = math.tau * i / 12
        x = round(94 * math.cos(a))
        y = round(94 * math.sin(a))
        angle = round(math.degrees(a))
        white = s3d.extrude(f"faceted_egg_white_{i}", s3d.poly([(0, -22), (16, 0), (0, 22), (-16, 0)]), 22)
        parts.append(s3d.at(s3d.material(white, *CERAMIC), x=x, y=y, z=4, rz=angle))
        yolk = s3d.extrude(f"piped_paprika_yolk_{i}", s3d.poly([(0, -12), (10, 0), (0, 12), (-10, 0)]), 22)
        parts.append(s3d.at(s3d.material(yolk, *YOLK), x=x, y=y, z=26, rz=angle))
    return s3d.assembly("easter_deviled_egg_platter", *parts)
