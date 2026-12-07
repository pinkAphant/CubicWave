"""Wizards Guild indigo arcane banner with glowing orb finial (860x460x2380mm)."""
import sand3d as s3d

CLOTH_MAT = ('velvet', '#2D2A7A')
EMBLEM_MAT = ('light', '#66D9FF')
POLE_MAT = ('oak', '#5E3E26')
BASE_MAT = ('marble', '#B8C0CC')


def build():
    parts = []
    # Weighted plinth base seated at z=0
    b1 = s3d.chamfer(s3d.box("banner_plinth_1", 460, 460, 90), 14)
    b2 = s3d.at(s3d.chamfer(s3d.box("banner_plinth_2", 320, 320, 90), 12), z=90)
    parts.extend([s3d.material(b1, *BASE_MAT), s3d.material(b2, *BASE_MAT)])
    with s3d.facets(16):
        pole = s3d.at(s3d.cylinder("banner_pole", 56, 2200), z=180)
        crossbar = s3d.at(s3d.cylinder("banner_crossbar", 42, 860), x=-430, y=-36, z=2260, ry=90)
        parts.extend([s3d.material(pole, *POLE_MAT), s3d.material(crossbar, *POLE_MAT)])
        for i, sx in enumerate((-1, 1)):
            cap = s3d.at(s3d.sphere("crossbar_cap_%d" % i, 64), x=sx * 430, y=-36, z=2248)
            parts.append(s3d.material(cap, *EMBLEM_MAT))
        fin = s3d.at(s3d.sphere("orb_finial", 130), z=2360)
        ring = s3d.at(s3d.torus("orb_halo", 180, 18), z=2425, rx=65)
        parts.extend([s3d.material(fin, *EMBLEM_MAT), s3d.material(ring, *POLE_MAT)])
    cloth = s3d.at(s3d.box("banner_cloth", 740, 26, 1280), y=-44, z=980)
    parts.append(s3d.material(cloth, *CLOTH_MAT))
    # Heraldic emblem relief and border trim
    emb_v = s3d.at(s3d.box("emblem_v", 96, 18, 420), y=-60, z=1480)
    emb_h = s3d.at(s3d.box("emblem_h", 320, 18, 96), y=-60, z=1650)
    trim_b = s3d.at(s3d.box("top_trim", 750, 32, 46), y=-44, z=2214)
    parts.extend([s3d.material(emb_v, *EMBLEM_MAT), s3d.material(emb_h, *EMBLEM_MAT), s3d.material(trim_b, *EMBLEM_MAT)])
    return s3d.assembly("banner_wizards_guild", *parts)
