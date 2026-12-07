"""Ardougne Fur Trader stall with folded pelts and timber canopy (1820x1120x2200mm)."""
import sand3d as s3d

WOOD_MAT = ('bark', '#5E432C')
AWN1_MAT = ('leather', '#7A5234')
AWN2_MAT = ('fabric', '#BFA68A')
GOODS_MAT = ('leather', '#9E7854')


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (sx, sy, ph) in enumerate(((-1, -1, 2040), (1, -1, 2040), (-1, 1, 2220), (1, 1, 2220))):
        post = s3d.at(s3d.box("stall_post_%d" % i, 84, 84, ph), x=sx * 850, y=sy * 500, z=0)
        parts.append(s3d.material(post, *WOOD_MAT))
    # Front counter apron, side skirts, and thick wooden tabletop
    front_skirt = s3d.at(s3d.box("front_skirt", 1680, 44, 840), y=-500, z=40)
    side_l = s3d.at(s3d.box("side_skirt_l", 44, 980, 840), x=-850, z=40)
    side_r = s3d.at(s3d.box("side_skirt_r", 44, 980, 840), x=850, z=40)
    counter = s3d.at(s3d.chamfer(s3d.box("counter_top", 1860, 1160, 64), 8), z=880)
    parts.extend([s3d.material(front_skirt, *WOOD_MAT), s3d.material(side_l, *WOOD_MAT), s3d.material(side_r, *WOOD_MAT), s3d.material(counter, *WOOD_MAT)])
    # Striped sloped canvas awning roof
    for i in range(6):
        sw = 1960 // 6
        sx = -980 + sw // 2 + i * sw
        stripe = s3d.at(s3d.box("awning_stripe_%d" % i, sw - 4, 1340, 36), x=sx, z=2110, rx=-11)
        mat = AWN1_MAT if i % 2 == 0 else AWN2_MAT
        parts.append(s3d.material(stripe, *mat))
        valance = s3d.at(s3d.box("awning_valance_%d" % i, sw - 4, 24, 150), x=sx, y=-665, z=1875)
        parts.append(s3d.material(valance, *mat))
    for i, (px, py, ph) in enumerate(((-440, -80, 72), (-60, 40, 86), (380, -40, 68), (160, 160, 92))):
        pelt = s3d.at(s3d.chamfer(s3d.box("fur_stack_%d" % i, 340, 280, ph), 18), x=px, y=py, z=944, rz=i * 11)
        parts.append(s3d.material(pelt, *GOODS_MAT))
    return s3d.assembly("stall_fur_trader", *parts)
