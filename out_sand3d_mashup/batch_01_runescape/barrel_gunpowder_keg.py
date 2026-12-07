"""Port Sarim red-banded gunpowder barrel with fuse plug (580x580x820mm)."""
import sand3d as s3d

WOOD_MAT = ('walnut', '#5A3A24')
HOOP_MAT = ('painted_metal', '#A82424')
ACCENT_MAT = ('fabric', '#D4C4A2')


def build():
    parts = []
    with s3d.facets(20):
        lower = s3d.cone("barrel_lower", 487, 410, 580)
        upper = s3d.at(s3d.cone("barrel_upper", 580, 410, 487), z=410)
        parts.extend([s3d.material(lower, *WOOD_MAT), s3d.material(upper, *WOOD_MAT)])
        for i, (hz, r_d) in enumerate(((90, 507), (278, 568), (541, 568), (730, 507))):
            hoop = s3d.at(s3d.torus("barrel_hoop_%d" % i, r_d, 26), z=hz)
            parts.append(s3d.material(hoop, *HOOP_MAT))
        chime = s3d.at(s3d.tube("top_chime", 487, 431, 44), z=800)
        bung = s3d.at(s3d.cylinder("top_bung", 56, 48), x=90, z=810)
        parts.extend([s3d.material(chime, *WOOD_MAT), s3d.material(bung, *ACCENT_MAT)])
    return s3d.assembly("barrel_gunpowder_keg", *parts)
