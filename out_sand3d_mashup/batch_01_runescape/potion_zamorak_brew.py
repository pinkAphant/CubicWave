"""Zamorak Brew horned crimson vial with black iron collar (148x148x275mm)."""
import sand3d as s3d

GLASS_MAT = ('glass', '#EBD8DA')
LIQUID_MAT = ('water', '#B81D2B')
CORK_MAT = ('oak', '#4A3228')
TRIM_MAT = ('steel', '#2A2B30')


def build():
    parts = []
    with s3d.facets(20):
        foot = s3d.cone("amp_foot", 84, 34, 60)
        belly = s3d.at(s3d.sphere("amp_belly", 136), z=28)
        liq = s3d.at(s3d.sphere("amp_liquid", 116), z=38)
        neck = s3d.at(s3d.cylinder("amp_neck", 48, 86), z=154)
        cork = s3d.at(s3d.cone("amp_cork", 36, 40, 44), z=235)
        parts.extend([s3d.material(foot, *TRIM_MAT), s3d.material(belly, *GLASS_MAT), s3d.material(liq, *LIQUID_MAT), s3d.material(neck, *GLASS_MAT), s3d.material(cork, *CORK_MAT)])
        for i, sx in enumerate((-1, 1)):
            hdl = s3d.at(s3d.torus("amp_handle_%d" % i, 64, 14), x=sx * 54, z=145, rx=90)
            parts.append(s3d.material(hdl, *TRIM_MAT))
    return s3d.assembly("potion_zamorak_brew", *parts)
