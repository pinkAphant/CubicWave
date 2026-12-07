"""Catherby Fishmonger stall with ice trough and stacked barrels (1900x1160x2220mm)."""
import sand3d as s3d

WOOD_MAT = ('pine', '#967146')
AWN1_MAT = ('fabric', '#2D6D8C')
AWN2_MAT = ('fabric', '#E8EEF0')
GOODS_MAT = ('water', '#54A8CC')


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (sx, sy, ph) in enumerate(((-1, -1, 2040), (1, -1, 2040), (-1, 1, 2220), (1, 1, 2220))):
        post = s3d.at(s3d.box("stall_post_%d" % i, 84, 84, ph), x=sx * 890, y=sy * 520, z=0)
        parts.append(s3d.material(post, *WOOD_MAT))
    # Front counter apron, side skirts, and thick wooden tabletop
    front_skirt = s3d.at(s3d.box("front_skirt", 1760, 44, 840), y=-520, z=40)
    side_l = s3d.at(s3d.box("side_skirt_l", 44, 1020, 840), x=-890, z=40)
    side_r = s3d.at(s3d.box("side_skirt_r", 44, 1020, 840), x=890, z=40)
    counter = s3d.at(s3d.chamfer(s3d.box("counter_top", 1940, 1200, 64), 8), z=880)
    parts.extend([s3d.material(front_skirt, *WOOD_MAT), s3d.material(side_l, *WOOD_MAT), s3d.material(side_r, *WOOD_MAT), s3d.material(counter, *WOOD_MAT)])
    # Striped sloped canvas awning roof
    for i in range(6):
        sw = 2040 // 6
        sx = -1020 + sw // 2 + i * sw
        stripe = s3d.at(s3d.box("awning_stripe_%d" % i, sw - 4, 1380, 36), x=sx, z=2110, rx=-11)
        mat = AWN1_MAT if i % 2 == 0 else AWN2_MAT
        parts.append(s3d.material(stripe, *mat))
        valance = s3d.at(s3d.box("awning_valance_%d" % i, sw - 4, 24, 150), x=sx, y=-685, z=1875)
        parts.append(s3d.material(valance, *mat))
    trough = s3d.at(s3d.box("ice_trough", 1260, 620, 110), z=944)
    parts.append(s3d.material(trough, *AWN2_MAT))
    for i, fx in enumerate((-420, -140, 140, 420)):
        fish = s3d.at(s3d.chamfer(s3d.box("fish_item_%d" % i, 220, 90, 54), 18), x=fx, y=-40, z=1054, rz=18)
        parts.append(s3d.material(fish, *GOODS_MAT))
    return s3d.assembly("stall_fishmonger", *parts)
