"""Attack potion round-bottom glass vial with cyan serum (120x120x250mm)."""
import sand3d as s3d

GLASS_MAT = ('glass', '#DDF5FF')
LIQUID_MAT = ('water', '#32C5E8')
CORK_MAT = ('oak', '#8C5F38')
TRIM_MAT = ('brass', '#C9A248')


def build():
    parts = []
    with s3d.facets(20):
        foot = s3d.cylinder("vial_foot", 78, 14)
        bulb = s3d.at(s3d.sphere("vial_bulb", 120), z=8)
        liq = s3d.at(s3d.sphere("vial_liquid", 104), z=16)
        neck = s3d.at(s3d.cylinder("vial_neck", 44, 88), z=118)
        lip = s3d.at(s3d.torus("vial_lip", 48, 14), z=198)
        collar = s3d.at(s3d.torus("vial_collar", 52, 10), z=130)
        cork = s3d.at(s3d.cone("vial_cork", 34, 48, 42), z=202)
        parts.extend([s3d.material(foot, *GLASS_MAT), s3d.material(bulb, *GLASS_MAT), s3d.material(liq, *LIQUID_MAT), s3d.material(neck, *GLASS_MAT), s3d.material(lip, *GLASS_MAT), s3d.material(collar, *TRIM_MAT), s3d.material(cork, *CORK_MAT)])
    return s3d.assembly("potion_attack_vial", *parts)
