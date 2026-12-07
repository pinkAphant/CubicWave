"""East Ardougne Silverware stall with polished chalices and bars (1800x1100x2260mm)."""
import sand3d as s3d

WOOD_MAT = ('walnut', '#614028')
AWN1_MAT = ('fabric', '#3D5E7A')
AWN2_MAT = ('fabric', '#DDE4EC')
GOODS_MAT = ('brushed_steel', '#B6C2CF')


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (sx, sy, ph) in enumerate(((-1, -1, 2040), (1, -1, 2040), (-1, 1, 2220), (1, 1, 2220))):
        post = s3d.at(s3d.box("stall_post_%d" % i, 84, 84, ph), x=sx * 840, y=sy * 490, z=0)
        parts.append(s3d.material(post, *WOOD_MAT))
    # Front counter apron, side skirts, and thick wooden tabletop
    front_skirt = s3d.at(s3d.box("front_skirt", 1660, 44, 840), y=-490, z=40)
    side_l = s3d.at(s3d.box("side_skirt_l", 44, 960, 840), x=-840, z=40)
    side_r = s3d.at(s3d.box("side_skirt_r", 44, 960, 840), x=840, z=40)
    counter = s3d.at(s3d.chamfer(s3d.box("counter_top", 1840, 1140, 64), 8), z=880)
    parts.extend([s3d.material(front_skirt, *WOOD_MAT), s3d.material(side_l, *WOOD_MAT), s3d.material(side_r, *WOOD_MAT), s3d.material(counter, *WOOD_MAT)])
    # Striped sloped canvas awning roof
    for i in range(6):
        sw = 1940 // 6
        sx = -970 + sw // 2 + i * sw
        stripe = s3d.at(s3d.box("awning_stripe_%d" % i, sw - 4, 1320, 36), x=sx, z=2110, rx=-11)
        mat = AWN1_MAT if i % 2 == 0 else AWN2_MAT
        parts.append(s3d.material(stripe, *mat))
        valance = s3d.at(s3d.box("awning_valance_%d" % i, sw - 4, 24, 150), x=sx, y=-655, z=1875)
        parts.append(s3d.material(valance, *mat))
    with s3d.facets(14):
        for i, cx in enumerate((-420, -140, 140, 420)):
            cup = s3d.at(s3d.cone("silver_chalice_%d" % i, 110, 180, 140), x=cx, y=-100, z=944)
            parts.append(s3d.material(cup, *GOODS_MAT))
    for i, bx in enumerate((-260, 0, 260)):
        bar = s3d.at(s3d.chamfer(s3d.box("silver_bar_%d" % i, 180, 90, 54), 10), x=bx, y=180, z=944)
        parts.append(s3d.material(bar, *GOODS_MAT))
    return s3d.assembly("stall_silverware", *parts)
