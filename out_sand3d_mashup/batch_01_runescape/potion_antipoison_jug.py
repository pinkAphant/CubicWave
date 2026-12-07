"""Antipoison stout emerald apothecary bottle with cork (144x144x240mm)."""
import sand3d as s3d

GLASS_MAT = ('glass', '#DCEFD9')
LIQUID_MAT = ('water', '#38A845')
CORK_MAT = ('oak', '#754C2C')
TRIM_MAT = ('leather', '#6E4A2C')


def build():
    parts = []
    with s3d.facets(20):
        b1 = s3d.sphere("bulb_lower", 140)
        b2 = s3d.at(s3d.sphere("bulb_upper", 96), z=104)
        liq = s3d.at(s3d.sphere("bulb_liquid", 120), z=10)
        waist = s3d.at(s3d.torus("bulb_waist", 82, 14), z=118)
        neck = s3d.at(s3d.cylinder("bulb_neck", 44, 36), z=188)
        cork = s3d.at(s3d.cone("bulb_cork", 34, 34, 42), z=214)
        parts.extend([s3d.material(b1, *GLASS_MAT), s3d.material(b2, *GLASS_MAT), s3d.material(liq, *LIQUID_MAT), s3d.material(waist, *TRIM_MAT), s3d.material(neck, *GLASS_MAT), s3d.material(cork, *CORK_MAT)])
    return s3d.assembly("potion_antipoison_jug", *parts)
