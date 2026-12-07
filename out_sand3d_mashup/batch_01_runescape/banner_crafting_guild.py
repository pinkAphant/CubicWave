"""Crafting Guild terracotta and copper workshop banner (840x440x2200mm)."""
import sand3d as s3d

CLOTH_MAT = ('fabric', '#B35634')
EMBLEM_MAT = ('copper', '#C47442')
POLE_MAT = ('oak', '#7C5532')
BASE_MAT = ('rock', '#706A62')


def build():
    parts = []
    # Weighted plinth base seated at z=0
    b1 = s3d.chamfer(s3d.box("banner_plinth_1", 460, 460, 90), 14)
    b2 = s3d.at(s3d.chamfer(s3d.box("banner_plinth_2", 320, 320, 90), 12), z=90)
    parts.extend([s3d.material(b1, *BASE_MAT), s3d.material(b2, *BASE_MAT)])
    with s3d.facets(16):
        pole = s3d.at(s3d.cylinder("banner_pole", 56, 2020), z=180)
        crossbar = s3d.at(s3d.cylinder("banner_crossbar", 42, 840), x=-420, y=-36, z=2080, ry=90)
        parts.extend([s3d.material(pole, *POLE_MAT), s3d.material(crossbar, *POLE_MAT)])
        for i, sx in enumerate((-1, 1)):
            cap = s3d.at(s3d.sphere("crossbar_cap_%d" % i, 64), x=sx * 420, y=-36, z=2068)
            parts.append(s3d.material(cap, *EMBLEM_MAT))
        fin = s3d.at(s3d.cone("spear_finial", 84, 190, 0), z=2200)
        parts.append(s3d.material(fin, *EMBLEM_MAT))
    upper = s3d.at(s3d.box("banner_upper", 720, 26, 1040), y=-44, z=1040)
    tip = s3d.at(s3d.cone("banner_tip", 720, 240, 20), y=-44, z=1040, rx=180)
    parts.extend([s3d.material(upper, *CLOTH_MAT), s3d.material(tip, *CLOTH_MAT)])
    # Heraldic emblem relief and border trim
    emb_v = s3d.at(s3d.box("emblem_v", 96, 18, 420), y=-60, z=1300)
    emb_h = s3d.at(s3d.box("emblem_h", 320, 18, 96), y=-60, z=1470)
    trim_b = s3d.at(s3d.box("top_trim", 730, 32, 46), y=-44, z=2034)
    parts.extend([s3d.material(emb_v, *EMBLEM_MAT), s3d.material(emb_h, *EMBLEM_MAT), s3d.material(trim_b, *EMBLEM_MAT)])
    return s3d.assembly("banner_crafting_guild", *parts)
