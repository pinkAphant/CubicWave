"""Al Kharid desert trader cart with sun-bleached canvas hood (2320x1280x1780mm)."""
import sand3d as s3d

WOOD_MAT = ('pine', '#B08952')
IRON_MAT = ('copper', '#9E5E36')
CARGO_MAT = ('fabric', '#E6D5B4')


def build():
    parts = []
    with s3d.facets(18):
        for i, (wx, sy) in enumerate(((-640, -1), (-640, 1), (640, -1), (640, 1))):
            wh = s3d.at(s3d.torus("wagon_wheel_%d" % i, 680, 56), x=wx, y=sy * 596, z=362, rx=90)
            hub = s3d.at(s3d.cylinder("wagon_hub_%d" % i, 120, 90), x=wx, y=sy * 596 - 45, z=362, rx=90)
            parts.extend([s3d.material(wh, *WOOD_MAT), s3d.material(hub, *IRON_MAT)])
        for i, ax in enumerate((-640, 640)):
            axle = s3d.at(s3d.cylinder("wagon_axle_%d" % i, 64, 1280), x=ax, y=-640, z=362, rx=90)
            parts.append(s3d.material(axle, *IRON_MAT))
    bed_raw = s3d.at(s3d.box("wagon_bed", 2040, 1100, 460), z=400)
    bed_cut = s3d.at(s3d.box("wagon_cut", 1920, 980, 400), z=460)
    parts.append(s3d.material(s3d.cut(bed_raw, bed_cut), *WOOD_MAT))
    tongue = s3d.at(s3d.box("draw_tongue", 640, 74, 68), x=1240, z=380)
    parts.append(s3d.material(tongue, *WOOD_MAT))
    with s3d.facets(18):
        canopy_raw = s3d.at(s3d.cylinder("canvas_canopy", 1120, 1980), x=-990, z=1240, ry=90)
        cut_b = s3d.at(s3d.box("canopy_cut", 2100, 1200, 600), z=640)
        parts.append(s3d.material(s3d.cut(canopy_raw, cut_b), *CARGO_MAT))
    return s3d.assembly("cart_alkharid_desert", *parts)
