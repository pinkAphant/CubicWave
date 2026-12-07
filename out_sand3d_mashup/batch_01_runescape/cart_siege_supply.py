"""Castle Wars iron-reinforced four-wheel siege supply wagon (2480x1360x1340mm)."""
import sand3d as s3d

WOOD_MAT = ('walnut', '#543622')
IRON_MAT = ('steel', '#2D3036')
CARGO_MAT = ('oak', '#7A5430')


def build():
    parts = []
    with s3d.facets(18):
        for i, (wx, sy) in enumerate(((-640, -1), (-640, 1), (640, -1), (640, 1))):
            wh = s3d.at(s3d.torus("wagon_wheel_%d" % i, 680, 56), x=wx, y=sy * 636, z=362, rx=90)
            hub = s3d.at(s3d.cylinder("wagon_hub_%d" % i, 120, 90), x=wx, y=sy * 636 - 45, z=362, rx=90)
            parts.extend([s3d.material(wh, *WOOD_MAT), s3d.material(hub, *IRON_MAT)])
        for i, ax in enumerate((-640, 640)):
            axle = s3d.at(s3d.cylinder("wagon_axle_%d" % i, 64, 1360), x=ax, y=-680, z=362, rx=90)
            parts.append(s3d.material(axle, *IRON_MAT))
    bed_raw = s3d.at(s3d.box("wagon_bed", 2040, 1100, 460), z=400)
    bed_cut = s3d.at(s3d.box("wagon_cut", 1920, 980, 400), z=460)
    parts.append(s3d.material(s3d.cut(bed_raw, bed_cut), *WOOD_MAT))
    tongue = s3d.at(s3d.box("draw_tongue", 640, 74, 68), x=1240, z=380)
    parts.append(s3d.material(tongue, *WOOD_MAT))
    for i, cx in enumerate((-580, 0, 580)):
        crate = s3d.at(s3d.box("wagon_crate_%d" % i, 460, 460, 460), x=cx, z=480)
        parts.append(s3d.material(crate, *CARGO_MAT))
    return s3d.assembly("cart_siege_supply", *parts)
