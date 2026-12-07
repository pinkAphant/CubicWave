"""Al Kharid Silk Merchant stall with rolled indigo and gold bolts (1880x1140x2280mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#744D2C')
AWN1_MAT = ('fabric', '#2A4B8D')
AWN2_MAT = ('fabric', '#E6C252')
GOODS_MAT = ('velvet', '#8A2B7A')


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (sx, sy, ph) in enumerate(((-1, -1, 2040), (1, -1, 2040), (-1, 1, 2220), (1, 1, 2220))):
        post = s3d.at(s3d.box("stall_post_%d" % i, 84, 84, ph), x=sx * 880, y=sy * 510, z=0)
        parts.append(s3d.material(post, *WOOD_MAT))
    # Front counter apron, side skirts, and thick wooden tabletop
    front_skirt = s3d.at(s3d.box("front_skirt", 1740, 44, 840), y=-510, z=40)
    side_l = s3d.at(s3d.box("side_skirt_l", 44, 1000, 840), x=-880, z=40)
    side_r = s3d.at(s3d.box("side_skirt_r", 44, 1000, 840), x=880, z=40)
    counter = s3d.at(s3d.chamfer(s3d.box("counter_top", 1920, 1180, 64), 8), z=880)
    parts.extend([s3d.material(front_skirt, *WOOD_MAT), s3d.material(side_l, *WOOD_MAT), s3d.material(side_r, *WOOD_MAT), s3d.material(counter, *WOOD_MAT)])
    # Striped sloped canvas awning roof
    for i in range(6):
        sw = 2020 // 6
        sx = -1010 + sw // 2 + i * sw
        stripe = s3d.at(s3d.box("awning_stripe_%d" % i, sw - 4, 1360, 36), x=sx, z=2110, rx=-11)
        mat = AWN1_MAT if i % 2 == 0 else AWN2_MAT
        parts.append(s3d.material(stripe, *mat))
        valance = s3d.at(s3d.box("awning_valance_%d" % i, sw - 4, 24, 150), x=sx, y=-675, z=1875)
        parts.append(s3d.material(valance, *mat))
    with s3d.facets(14):
        for i, bx in enumerate((-540, -270, 0, 270, 540)):
            bolt = s3d.at(s3d.cylinder("silk_bolt_%d" % i, 150, 520), x=bx, y=-240, z=1019, rx=90)
            mat = GOODS_MAT if i % 2 == 0 else AWN1_MAT
            parts.append(s3d.material(bolt, *mat))
    return s3d.assembly("stall_silk_merchant", *parts)
