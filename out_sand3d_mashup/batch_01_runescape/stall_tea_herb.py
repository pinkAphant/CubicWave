"""Varrock Tea and Herb stall with ceramic teapots and herb bundles (1760x1080x2200mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#7B5532')
AWN1_MAT = ('fabric', '#3A7342')
AWN2_MAT = ('fabric', '#ECE4CE')
GOODS_MAT = ('ceramic', '#C77D4E')


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (sx, sy, ph) in enumerate(((-1, -1, 2040), (1, -1, 2040), (-1, 1, 2220), (1, 1, 2220))):
        post = s3d.at(s3d.box("stall_post_%d" % i, 84, 84, ph), x=sx * 820, y=sy * 480, z=0)
        parts.append(s3d.material(post, *WOOD_MAT))
    # Front counter apron, side skirts, and thick wooden tabletop
    front_skirt = s3d.at(s3d.box("front_skirt", 1620, 44, 840), y=-480, z=40)
    side_l = s3d.at(s3d.box("side_skirt_l", 44, 940, 840), x=-820, z=40)
    side_r = s3d.at(s3d.box("side_skirt_r", 44, 940, 840), x=820, z=40)
    counter = s3d.at(s3d.chamfer(s3d.box("counter_top", 1800, 1120, 64), 8), z=880)
    parts.extend([s3d.material(front_skirt, *WOOD_MAT), s3d.material(side_l, *WOOD_MAT), s3d.material(side_r, *WOOD_MAT), s3d.material(counter, *WOOD_MAT)])
    # Striped sloped canvas awning roof
    for i in range(6):
        sw = 1900 // 6
        sx = -950 + sw // 2 + i * sw
        stripe = s3d.at(s3d.box("awning_stripe_%d" % i, sw - 4, 1300, 36), x=sx, z=2110, rx=-11)
        mat = AWN1_MAT if i % 2 == 0 else AWN2_MAT
        parts.append(s3d.material(stripe, *mat))
        valance = s3d.at(s3d.box("awning_valance_%d" % i, sw - 4, 24, 150), x=sx, y=-645, z=1875)
        parts.append(s3d.material(valance, *mat))
    with s3d.facets(14):
        for i, tx in enumerate((-420, 0, 420)):
            pot = s3d.at(s3d.sphere("teapot_%d" % i, 180), x=tx, y=-80, z=944)
            cup = s3d.at(s3d.cylinder("teacup_%d" % i, 86, 80), x=tx + 150, y=-140, z=944)
            parts.extend([s3d.material(pot, *GOODS_MAT), s3d.material(cup, *AWN2_MAT)])
    return s3d.assembly("stall_tea_herb", *parts)
