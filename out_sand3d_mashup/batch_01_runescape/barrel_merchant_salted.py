"""Catherby salted-provisions sealed oak shipping barrel (600x600x860mm)."""
import sand3d as s3d

WOOD_MAT = ('pine', '#9E7648')
HOOP_MAT = ('steel', '#434850')
ACCENT_MAT = ('oak', '#6B492A')


def build():
    parts = []
    with s3d.facets(20):
        lower = s3d.cone("barrel_lower", 504, 430, 600)
        upper = s3d.at(s3d.cone("barrel_upper", 600, 430, 504), z=430)
        parts.extend([s3d.material(lower, *WOOD_MAT), s3d.material(upper, *WOOD_MAT)])
        for i, (hz, r_d) in enumerate(((90, 525), (292, 588), (567, 588), (770, 525))):
            hoop = s3d.at(s3d.torus("barrel_hoop_%d" % i, r_d, 26), z=hz)
            parts.append(s3d.material(hoop, *HOOP_MAT))
        chime = s3d.at(s3d.tube("top_chime", 504, 448, 44), z=840)
        bung = s3d.at(s3d.cylinder("top_bung", 56, 48), x=90, z=850)
        parts.extend([s3d.material(chime, *WOOD_MAT), s3d.material(bung, *ACCENT_MAT)])
    return s3d.assembly("barrel_merchant_salted", *parts)
