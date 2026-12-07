"""Ardougne Baker's stall with loaves, cakes, and striped red awning (1840x1120x2240mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#7D5632')
AWN1_MAT = ('fabric', '#B82E2E')
AWN2_MAT = ('fabric', '#F2E9D8')
GOODS_MAT = ('pine', '#C88E4A')


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (sx, sy, ph) in enumerate(((-1, -1, 2040), (1, -1, 2040), (-1, 1, 2220), (1, 1, 2220))):
        post = s3d.at(s3d.box("stall_post_%d" % i, 84, 84, ph), x=sx * 860, y=sy * 500, z=0)
        parts.append(s3d.material(post, *WOOD_MAT))
    # Front counter apron, side skirts, and thick wooden tabletop
    front_skirt = s3d.at(s3d.box("front_skirt", 1700, 44, 840), y=-500, z=40)
    side_l = s3d.at(s3d.box("side_skirt_l", 44, 980, 840), x=-860, z=40)
    side_r = s3d.at(s3d.box("side_skirt_r", 44, 980, 840), x=860, z=40)
    counter = s3d.at(s3d.chamfer(s3d.box("counter_top", 1880, 1160, 64), 8), z=880)
    parts.extend([s3d.material(front_skirt, *WOOD_MAT), s3d.material(side_l, *WOOD_MAT), s3d.material(side_r, *WOOD_MAT), s3d.material(counter, *WOOD_MAT)])
    # Striped sloped canvas awning roof
    for i in range(6):
        sw = 1980 // 6
        sx = -990 + sw // 2 + i * sw
        stripe = s3d.at(s3d.box("awning_stripe_%d" % i, sw - 4, 1340, 36), x=sx, z=2110, rx=-11)
        mat = AWN1_MAT if i % 2 == 0 else AWN2_MAT
        parts.append(s3d.material(stripe, *mat))
        valance = s3d.at(s3d.box("awning_valance_%d" % i, sw - 4, 24, 150), x=sx, y=-665, z=1875)
        parts.append(s3d.material(valance, *mat))
    for i, lx in enumerate((-520, -240, 40, 320, 560)):
        loaf = s3d.at(s3d.chamfer(s3d.box("bread_loaf_%d" % i, 210, 140, 105), 32), x=lx, y=-120, z=944)
        parts.append(s3d.material(loaf, *GOODS_MAT))
    for i, cx in enumerate((-360, 160)):
        cake = s3d.at(s3d.cylinder("tiered_cake_%d" % i, 220, 95), x=cx, y=180, z=944)
        icing = s3d.at(s3d.cylinder("cake_icing_%d" % i, 200, 32), x=cx, y=180, z=1039)
        parts.extend([s3d.material(cake, *GOODS_MAT), s3d.material(icing, *AWN2_MAT)])
    return s3d.assembly("stall_bakers_bread", *parts)
