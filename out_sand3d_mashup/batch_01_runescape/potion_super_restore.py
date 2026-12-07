"""Super Restore pink apothecary square bottle with wax seal (128x128x270mm)."""
import sand3d as s3d

GLASS_MAT = ('glass', '#F5E2EB')
LIQUID_MAT = ('water', '#D93B7A')
CORK_MAT = ('oak', '#7A4F30')
TRIM_MAT = ('velvet', '#9E1F46')


def build():
    parts = []
    with s3d.facets(20):
        body = s3d.chamfer(s3d.box("sq_bottle", 120, 120, 155), 14)
        liq = s3d.at(s3d.box("sq_liquid", 102, 102, 118), z=12)
        shoulder = s3d.at(s3d.cone("sq_shoulder", 118, 32, 46), z=155)
        neck = s3d.at(s3d.cylinder("sq_neck", 46, 46), z=187)
        seal = s3d.at(s3d.cylinder("wax_seal", 44, 14), y=-62, z=95, rx=90)
        cork = s3d.at(s3d.cone("sq_cork", 36, 40, 42), z=230)
        parts.extend([s3d.material(body, *GLASS_MAT), s3d.material(liq, *LIQUID_MAT), s3d.material(shoulder, *GLASS_MAT), s3d.material(neck, *GLASS_MAT), s3d.material(seal, *TRIM_MAT), s3d.material(cork, *CORK_MAT)])
    return s3d.assembly("potion_super_restore", *parts)
