"""Rangers Guild forest-green archery pavilion banner (840x440x2240mm)."""
import sand3d as s3d

CLOTH_MAT = ('fabric', '#2F6638')
EMBLEM_MAT = ('brass', '#CFA648')
POLE_MAT = ('pine', '#8F6A40')
BASE_MAT = ('oak', '#664628')


def build():
    parts = []
    # Weighted plinth base seated at z=0
    b1 = s3d.chamfer(s3d.box("banner_plinth_1", 460, 460, 90), 14)
    b2 = s3d.at(s3d.chamfer(s3d.box("banner_plinth_2", 320, 320, 90), 12), z=90)
    parts.extend([s3d.material(b1, *BASE_MAT), s3d.material(b2, *BASE_MAT)])
    with s3d.facets(16):
        pole = s3d.at(s3d.cylinder("banner_pole", 56, 2060), z=180)
        crossbar = s3d.at(s3d.cylinder("banner_crossbar", 42, 840), x=-420, y=-36, z=2120, ry=90)
        parts.extend([s3d.material(pole, *POLE_MAT), s3d.material(crossbar, *POLE_MAT)])
        for i, sx in enumerate((-1, 1)):
            cap = s3d.at(s3d.sphere("crossbar_cap_%d" % i, 64), x=sx * 420, y=-36, z=2108)
            parts.append(s3d.material(cap, *EMBLEM_MAT))
        fin = s3d.at(s3d.cone("spear_finial", 84, 190, 0), z=2240)
        parts.append(s3d.material(fin, *EMBLEM_MAT))
    cloth_raw = s3d.at(s3d.box("banner_cloth_raw", 720, 26, 1280), y=-44, z=840)
    notch = s3d.at(s3d.cone("swallowtail_notch", 340, 260, 0), y=-44, z=830)
    cloth = s3d.cut(cloth_raw, notch)
    parts.append(s3d.material(cloth, *CLOTH_MAT))
    # Heraldic emblem relief and border trim
    emb_v = s3d.at(s3d.box("emblem_v", 96, 18, 420), y=-60, z=1340)
    emb_h = s3d.at(s3d.box("emblem_h", 320, 18, 96), y=-60, z=1510)
    trim_b = s3d.at(s3d.box("top_trim", 730, 32, 46), y=-44, z=2074)
    parts.extend([s3d.material(emb_v, *EMBLEM_MAT), s3d.material(emb_h, *EMBLEM_MAT), s3d.material(trim_b, *EMBLEM_MAT)])
    return s3d.assembly("banner_rangers_guild", *parts)
