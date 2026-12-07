"""Legends Guild white-and-gold marble plinth banner (920x480x2420mm)."""
import sand3d as s3d

CLOTH_MAT = ('fabric', '#ECEEF2')
EMBLEM_MAT = ('brass', '#E8C34C')
POLE_MAT = ('brushed_steel', '#9AA4B2')
BASE_MAT = ('marble', '#DCE0E8')


def build():
    parts = []
    # Weighted plinth base seated at z=0
    b1 = s3d.chamfer(s3d.box("banner_plinth_1", 460, 460, 90), 14)
    b2 = s3d.at(s3d.chamfer(s3d.box("banner_plinth_2", 320, 320, 90), 12), z=90)
    parts.extend([s3d.material(b1, *BASE_MAT), s3d.material(b2, *BASE_MAT)])
    with s3d.facets(16):
        pole = s3d.at(s3d.cylinder("banner_pole", 56, 2240), z=180)
        crossbar = s3d.at(s3d.cylinder("banner_crossbar", 42, 920), x=-460, y=-36, z=2300, ry=90)
        parts.extend([s3d.material(pole, *POLE_MAT), s3d.material(crossbar, *POLE_MAT)])
        for i, sx in enumerate((-1, 1)):
            cap = s3d.at(s3d.sphere("crossbar_cap_%d" % i, 64), x=sx * 460, y=-36, z=2288)
            parts.append(s3d.material(cap, *EMBLEM_MAT))
        fin = s3d.at(s3d.cone("spear_finial", 84, 190, 0), z=2420)
        parts.append(s3d.material(fin, *EMBLEM_MAT))
    cloth = s3d.at(s3d.box("banner_cloth", 800, 26, 1280), y=-44, z=1020)
    parts.append(s3d.material(cloth, *CLOTH_MAT))
    for i, tx in enumerate((-340, 0, 340)):
        tas = s3d.at(s3d.cone("banner_tassel_%d" % i, 44, 110, 16), x=tx, y=-44, z=915)
        parts.append(s3d.material(tas, *EMBLEM_MAT))
    # Heraldic emblem relief and border trim
    emb_v = s3d.at(s3d.box("emblem_v", 96, 18, 420), y=-60, z=1520)
    emb_h = s3d.at(s3d.box("emblem_h", 320, 18, 96), y=-60, z=1690)
    trim_b = s3d.at(s3d.box("top_trim", 810, 32, 46), y=-44, z=2254)
    parts.extend([s3d.material(emb_v, *EMBLEM_MAT), s3d.material(emb_h, *EMBLEM_MAT), s3d.material(trim_b, *EMBLEM_MAT)])
    return s3d.assembly("banner_legends_guild", *parts)
