"""Rellekka Crossbow and Arrow stall with quiver rack (1860x1120x2260mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#6E4A2A')
AWN1_MAT = ('fabric', '#6B3A2C')
AWN2_MAT = ('fabric', '#D4C2A6')
GOODS_MAT = ('steel', '#525862')


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (sx, sy, ph) in enumerate(((-1, -1, 2040), (1, -1, 2040), (-1, 1, 2220), (1, 1, 2220))):
        post = s3d.at(s3d.box("stall_post_%d" % i, 84, 84, ph), x=sx * 870, y=sy * 500, z=0)
        parts.append(s3d.material(post, *WOOD_MAT))
    # Front counter apron, side skirts, and thick wooden tabletop
    front_skirt = s3d.at(s3d.box("front_skirt", 1720, 44, 840), y=-500, z=40)
    side_l = s3d.at(s3d.box("side_skirt_l", 44, 980, 840), x=-870, z=40)
    side_r = s3d.at(s3d.box("side_skirt_r", 44, 980, 840), x=870, z=40)
    counter = s3d.at(s3d.chamfer(s3d.box("counter_top", 1900, 1160, 64), 8), z=880)
    parts.extend([s3d.material(front_skirt, *WOOD_MAT), s3d.material(side_l, *WOOD_MAT), s3d.material(side_r, *WOOD_MAT), s3d.material(counter, *WOOD_MAT)])
    # Striped sloped canvas awning roof
    for i in range(6):
        sw = 2000 // 6
        sx = -1000 + sw // 2 + i * sw
        stripe = s3d.at(s3d.box("awning_stripe_%d" % i, sw - 4, 1340, 36), x=sx, z=2110, rx=-11)
        mat = AWN1_MAT if i % 2 == 0 else AWN2_MAT
        parts.append(s3d.material(stripe, *mat))
        valance = s3d.at(s3d.box("awning_valance_%d" % i, sw - 4, 24, 150), x=sx, y=-665, z=1875)
        parts.append(s3d.material(valance, *mat))
    with s3d.facets(12):
        for i, qx in enumerate((-460, 460)):
            quiv = s3d.at(s3d.cylinder("arrow_quiver_%d" % i, 160, 380), x=qx, y=120, z=944)
            parts.append(s3d.material(quiv, *AWN1_MAT))
    for i, bx in enumerate((-180, 180)):
        bow = s3d.at(s3d.box("crossbow_stock_%d" % i, 90, 380, 44), x=bx, y=-60, z=944)
        prod = s3d.at(s3d.box("crossbow_prod_%d" % i, 320, 36, 36), x=bx, y=-180, z=960)
        parts.extend([s3d.material(bow, *WOOD_MAT), s3d.material(prod, *GOODS_MAT)])
    return s3d.assembly("stall_crossbow_fletcher", *parts)
