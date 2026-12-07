"""Falador Gem Merchant stall with velvet tray and cut sapphires (1780x1100x2260mm)."""
import sand3d as s3d

WOOD_MAT = ('walnut', '#593A23')
AWN1_MAT = ('velvet', '#2B3D78')
AWN2_MAT = ('fabric', '#E8ECF2')
GOODS_MAT = ('light', '#4CD8FF')


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (sx, sy, ph) in enumerate(((-1, -1, 2040), (1, -1, 2040), (-1, 1, 2220), (1, 1, 2220))):
        post = s3d.at(s3d.box("stall_post_%d" % i, 84, 84, ph), x=sx * 830, y=sy * 490, z=0)
        parts.append(s3d.material(post, *WOOD_MAT))
    # Front counter apron, side skirts, and thick wooden tabletop
    front_skirt = s3d.at(s3d.box("front_skirt", 1640, 44, 840), y=-490, z=40)
    side_l = s3d.at(s3d.box("side_skirt_l", 44, 960, 840), x=-830, z=40)
    side_r = s3d.at(s3d.box("side_skirt_r", 44, 960, 840), x=830, z=40)
    counter = s3d.at(s3d.chamfer(s3d.box("counter_top", 1820, 1140, 64), 8), z=880)
    parts.extend([s3d.material(front_skirt, *WOOD_MAT), s3d.material(side_l, *WOOD_MAT), s3d.material(side_r, *WOOD_MAT), s3d.material(counter, *WOOD_MAT)])
    # Striped sloped canvas awning roof
    for i in range(6):
        sw = 1920 // 6
        sx = -960 + sw // 2 + i * sw
        stripe = s3d.at(s3d.box("awning_stripe_%d" % i, sw - 4, 1320, 36), x=sx, z=2110, rx=-11)
        mat = AWN1_MAT if i % 2 == 0 else AWN2_MAT
        parts.append(s3d.material(stripe, *mat))
        valance = s3d.at(s3d.box("awning_valance_%d" % i, sw - 4, 24, 150), x=sx, y=-655, z=1875)
        parts.append(s3d.material(valance, *mat))
    tray = s3d.at(s3d.box("velvet_tray", 1120, 560, 34), z=944)
    parts.append(s3d.material(tray, *AWN1_MAT))
    with s3d.facets(6):
        for i, gx in enumerate((-380, -190, 0, 190, 380)):
            gem = s3d.at(s3d.cone("cut_gem_%d" % i, 110, 95, 0), x=gx, y=-60, z=978)
            parts.append(s3d.material(gem, *GOODS_MAT))
    return s3d.assembly("stall_gem_merchant", *parts)
