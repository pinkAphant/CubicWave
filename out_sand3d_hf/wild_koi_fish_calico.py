"""Calico orange-white-black ornamental koi fish (170x460x140 mm, base at z=0).

Seven-section gently S-curved faceted oval loft in white ceramic with proud orange
and charcoal saddle patches, swept pectoral fin paddles, an upright dorsal crest,
twin whiskers, and a flared forked caudal tail blade.
"""
import sand3d as s3d

WHITE = ("ceramic", "#F2EEE4")
ORANGE = ("glossy_plastic", "#E8711A")
CHARCOAL = ("glossy_plastic", "#2B2B30")
CREAM = ("plastic", "#EFE6D2")


def _sec(w, h, y, dx, z):
    return s3d.at(s3d.ellipse(w, h), x=dx, y=y, z=z, rx=90)


def build():
    secs = [(-180, 0, 36, 40, 30), (-120, 8, 80, 80, 48), (-55, 14, 120, 100, 55),
            (10, 10, 148, 108, 55), (75, 0, 134, 98, 52), (140, -10, 100, 76, 44),
            (200, -14, 56, 48, 36)]
    with s3d.facets(8):
        body = s3d.loft("koi_body", *[_sec(w, h, y, dx, z)
                                      for y, dx, w, h, z in secs])
    body = s3d.material(body, *WHITE)

    with s3d.facets(8):
        saddle = s3d.at(s3d.dome("orange_saddle", 150, 55), x=10, y=10, z=72)
        patch = s3d.at(s3d.dome("charcoal_patch", 90, 40), x=-10, y=150, z=58)
    saddle = s3d.material(saddle, *ORANGE)
    patch = s3d.material(patch, *CHARCOAL)

    fin_l = s3d.at(s3d.material(s3d.wedge("pectoral_fin", 12, 84, 44), *CREAM),
                   x=-62, y=30, z=14, ry=24, rz=25)
    fin_r = s3d.at(s3d.material(s3d.wedge("pectoral_fin", 12, 84, 44), *CREAM),
                   x=62, y=30, z=14, ry=-24, rz=-25)

    dorsal = s3d.at(s3d.material(s3d.wedge("dorsal_crest", 12, 120, 36), *ORANGE),
                    x=4, y=6, z=104)

    with s3d.facets(8):
        whisk_l = s3d.cylinder("whisker", 10, 30)
        whisk_r = s3d.cylinder("whisker", 10, 30)
    whisk_l = s3d.at(s3d.material(whisk_l, *CREAM), x=-24, y=198, z=26, rx=-60)
    whisk_r = s3d.at(s3d.material(whisk_r, *CREAM), x=2, y=198, z=26, rx=-60)

    tail_l = s3d.at(s3d.material(s3d.wedge("tail_lobe", 10, 56, 52), *WHITE),
                    x=-4, y=-206, z=8, rz=14)
    tail_r = s3d.at(s3d.material(s3d.wedge("tail_lobe", 10, 56, 52), *WHITE),
                    x=4, y=-206, z=12, rz=-14)

    return s3d.assembly("wild_koi_fish_calico",
                        body, saddle, patch, fin_l, fin_r, dorsal,
                        whisk_l, whisk_r, tail_l, tail_r)
