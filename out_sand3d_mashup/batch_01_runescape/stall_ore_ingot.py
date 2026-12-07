"""Keldagrim Ore and Ingot stall with stacked gold and mithril bars (1880x1160x2240mm)."""
import sand3d as s3d

WOOD_MAT = ('walnut', '#5A3C24')
AWN1_MAT = ('fabric', '#545862')
AWN2_MAT = ('fabric', '#D4A848')
GOODS_MAT = ('brass', '#E0B94A')


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (sx, sy, ph) in enumerate(((-1, -1, 2040), (1, -1, 2040), (-1, 1, 2220), (1, 1, 2220))):
        post = s3d.at(s3d.box("stall_post_%d" % i, 84, 84, ph), x=sx * 880, y=sy * 520, z=0)
        parts.append(s3d.material(post, *WOOD_MAT))
    # Front counter apron, side skirts, and thick wooden tabletop
    front_skirt = s3d.at(s3d.box("front_skirt", 1740, 44, 840), y=-520, z=40)
    side_l = s3d.at(s3d.box("side_skirt_l", 44, 1020, 840), x=-880, z=40)
    side_r = s3d.at(s3d.box("side_skirt_r", 44, 1020, 840), x=880, z=40)
    counter = s3d.at(s3d.chamfer(s3d.box("counter_top", 1920, 1200, 64), 8), z=880)
    parts.extend([s3d.material(front_skirt, *WOOD_MAT), s3d.material(side_l, *WOOD_MAT), s3d.material(side_r, *WOOD_MAT), s3d.material(counter, *WOOD_MAT)])
    # Striped sloped canvas awning roof
    for i in range(6):
        sw = 2020 // 6
        sx = -1010 + sw // 2 + i * sw
        stripe = s3d.at(s3d.box("awning_stripe_%d" % i, sw - 4, 1380, 36), x=sx, z=2110, rx=-11)
        mat = AWN1_MAT if i % 2 == 0 else AWN2_MAT
        parts.append(s3d.material(stripe, *mat))
        valance = s3d.at(s3d.box("awning_valance_%d" % i, sw - 4, 24, 150), x=sx, y=-685, z=1875)
        parts.append(s3d.material(valance, *mat))
    for row in range(2):
        for i, ix in enumerate((-480, -240, 0, 240, 480)):
            bar = s3d.at(s3d.chamfer(s3d.box("ingot_%d_%d" % (row, i), 170, 96, 56), 12), x=ix, y=-120 + row * 190, z=944)
            parts.append(s3d.material(bar, *GOODS_MAT))
    return s3d.assembly("stall_ore_ingot", *parts)
