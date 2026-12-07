"""Saradomin Brew teardrop holy flask with golden nectar (136x136x280mm)."""
import sand3d as s3d

GLASS_MAT = ('glass', '#F7F4DC')
LIQUID_MAT = ('water', '#F2C94C')
CORK_MAT = ('oak', '#8B6438')
TRIM_MAT = ('brass', '#E0BD52')


def build():
    parts = []
    with s3d.facets(20):
        base = s3d.cylinder("drop_base", 86, 16)
        lower = s3d.at(s3d.sphere("drop_bulb", 134), z=12)
        upper = s3d.at(s3d.cone("drop_taper", 124, 110, 44), z=94)
        liq = s3d.at(s3d.sphere("drop_liquid", 114), z=22)
        neck = s3d.at(s3d.cylinder("drop_neck", 44, 46), z=204)
        collar = s3d.at(s3d.torus("drop_collar", 52, 12), z=204)
        cork = s3d.at(s3d.cone("drop_cork", 34, 38, 42), z=242)
        parts.extend([s3d.material(base, *TRIM_MAT), s3d.material(lower, *GLASS_MAT), s3d.material(upper, *GLASS_MAT), s3d.material(liq, *LIQUID_MAT), s3d.material(neck, *GLASS_MAT), s3d.material(collar, *TRIM_MAT), s3d.material(cork, *CORK_MAT)])
    return s3d.assembly("potion_saradomin_brew", *parts)
