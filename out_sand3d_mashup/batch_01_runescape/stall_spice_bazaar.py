"""Ardougne Spice Bazaar stall with clay bowls of saffron and chili (1860x1140x2240mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#7C5430')
AWN1_MAT = ('fabric', '#C96A24')
AWN2_MAT = ('fabric', '#F0D488')
GOODS_MAT = ('ceramic', '#A65336')


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (sx, sy, ph) in enumerate(((-1, -1, 2040), (1, -1, 2040), (-1, 1, 2220), (1, 1, 2220))):
        post = s3d.at(s3d.box("stall_post_%d" % i, 84, 84, ph), x=sx * 870, y=sy * 510, z=0)
        parts.append(s3d.material(post, *WOOD_MAT))
    # Front counter apron, side skirts, and thick wooden tabletop
    front_skirt = s3d.at(s3d.box("front_skirt", 1720, 44, 840), y=-510, z=40)
    side_l = s3d.at(s3d.box("side_skirt_l", 44, 1000, 840), x=-870, z=40)
    side_r = s3d.at(s3d.box("side_skirt_r", 44, 1000, 840), x=870, z=40)
    counter = s3d.at(s3d.chamfer(s3d.box("counter_top", 1900, 1180, 64), 8), z=880)
    parts.extend([s3d.material(front_skirt, *WOOD_MAT), s3d.material(side_l, *WOOD_MAT), s3d.material(side_r, *WOOD_MAT), s3d.material(counter, *WOOD_MAT)])
    # Striped sloped canvas awning roof
    for i in range(6):
        sw = 2000 // 6
        sx = -1000 + sw // 2 + i * sw
        stripe = s3d.at(s3d.box("awning_stripe_%d" % i, sw - 4, 1360, 36), x=sx, z=2110, rx=-11)
        mat = AWN1_MAT if i % 2 == 0 else AWN2_MAT
        parts.append(s3d.material(stripe, *mat))
        valance = s3d.at(s3d.box("awning_valance_%d" % i, sw - 4, 24, 150), x=sx, y=-675, z=1875)
        parts.append(s3d.material(valance, *mat))
    with s3d.facets(14):
        for i, sx in enumerate((-500, -170, 170, 500)):
            bowl = s3d.at(s3d.cone("spice_bowl_%d" % i, 240, 110, 170), x=sx, y=-80, z=944)
            mound = s3d.at(s3d.dome("spice_mound_%d" % i, 210, 95), x=sx, y=-80, z=1044)
            parts.extend([s3d.material(bowl, *GOODS_MAT), s3d.material(mound, *(AWN1_MAT if i % 2 == 0 else AWN2_MAT))])
    return s3d.assembly("stall_spice_bazaar", *parts)
