"""Overload faceted black-violet crystal flask with glowing core (150x150x300mm)."""
import sand3d as s3d

GLASS_MAT = ('glass', '#C8BFE0')
LIQUID_MAT = ('light', '#9B4DFF')
CORK_MAT = ('steel', '#32303B')
TRIM_MAT = ('brass', '#D6B44C')


def build():
    parts = []
    with s3d.facets(20):
        # Hexagonal crystal flask
        with s3d.facets(6):
            base = s3d.cone("crys_base", 92, 34, 138)
            mid = s3d.at(s3d.cylinder("crys_mid", 138, 110), z=34)
            top = s3d.at(s3d.cone("crys_top", 138, 56, 48), z=144)
            liq = s3d.at(s3d.cylinder("crys_liquid", 112, 108), z=32)
            neck = s3d.at(s3d.cylinder("crys_neck", 48, 52), z=200)
            band = s3d.at(s3d.cylinder("crys_band", 144, 18), z=82)
            stopper = s3d.at(s3d.cone("crys_stopper", 44, 52, 10), z=248)
            parts.extend([s3d.material(base, *GLASS_MAT), s3d.material(mid, *GLASS_MAT), s3d.material(top, *GLASS_MAT), s3d.material(liq, *LIQUID_MAT), s3d.material(neck, *GLASS_MAT), s3d.material(band, *TRIM_MAT), s3d.material(stopper, *CORK_MAT)])
    return s3d.assembly("potion_overload_crystal", *parts)
