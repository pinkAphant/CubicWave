"""Taverley apothecary two-wheel herb and potion supply cart (2060x1160x1200mm)."""
import sand3d as s3d

WOOD_MAT = ('walnut', '#614028')
IRON_MAT = ('brass', '#C99F42')
CARGO_MAT = ('leaf', '#4B7E3E')


def build():
    parts = []
    with s3d.facets(20):
        for i, sy in enumerate((-1, 1)):
            wh = s3d.at(s3d.torus("cart_wheel_%d" % i, 740, 58), y=sy * 536, z=400, rx=90)
            hub = s3d.at(s3d.cylinder("wheel_hub_%d" % i, 130, 96), y=sy * 536 - 48, z=400, rx=90)
            parts.extend([s3d.material(wh, *WOOD_MAT), s3d.material(hub, *IRON_MAT)])
            for j in range(4):
                sp = s3d.at(s3d.box("spoke_%d_%d" % (i, j), 32, 32, 340), y=sy * 536, z=400, ry=j * 90)
                parts.append(s3d.material(sp, *WOOD_MAT))
        axle = s3d.at(s3d.cylinder("cart_axle", 68, 1160), y=-580, z=400, rx=90)
        parts.append(s3d.material(axle, *IRON_MAT))
    # Pulling shafts + resting props
    for i, sy in enumerate((-1, 1)):
        shaft = s3d.at(s3d.box("pull_shaft_%d" % i, 920, 62, 62), x=980, y=sy * 360, z=430)
        prop = s3d.at(s3d.box("rest_prop_%d" % i, 56, 56, 430), x=780, y=sy * 360, z=0)
        parts.extend([s3d.material(shaft, *WOOD_MAT), s3d.material(prop, *WOOD_MAT)])
    bed_raw = s3d.at(s3d.box("cart_bed", 1420, 1020, 480), x=-120, z=430)
    bed_cut = s3d.at(s3d.box("cart_bed_cut", 1320, 920, 420), x=-120, z=490)
    parts.append(s3d.material(s3d.cut(bed_raw, bed_cut), *WOOD_MAT))
    for i, (cx, cy) in enumerate(((-440, -200), (-80, 180), (260, -140), (-220, 160))):
        c = s3d.at(s3d.chamfer(s3d.box("cargo_blk_%d" % i, 380, 340, 320), 20), x=cx, y=cy, z=520)
        parts.append(s3d.material(c, *CARGO_MAT))
    return s3d.assembly("cart_apothecary_herb", *parts)
