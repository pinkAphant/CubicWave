"""Varrock rainwater collection oak butt with copper spout (680x680x940mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#744F2E')
HOOP_MAT = ('copper', '#B3683C')
ACCENT_MAT = ('water', '#3290C4')


def build():
    parts = []
    with s3d.facets(20):
        lower = s3d.cone("barrel_lower", 571, 470, 680)
        upper = s3d.at(s3d.cone("barrel_upper", 680, 470, 571), z=470)
        parts.extend([s3d.material(lower, *WOOD_MAT), s3d.material(upper, *WOOD_MAT)])
        for i, (hz, r_d) in enumerate(((90, 594), (319, 668), (620, 668), (850, 594))):
            hoop = s3d.at(s3d.torus("barrel_hoop_%d" % i, r_d, 26), z=hz)
            parts.append(s3d.material(hoop, *HOOP_MAT))
        rim = s3d.at(s3d.tube("vat_rim", 581, 507, 60), z=920)
        liq = s3d.at(s3d.cylinder("vat_contents", 501, 32), z=930)
        parts.extend([s3d.material(rim, *WOOD_MAT), s3d.material(liq, *ACCENT_MAT)])
    return s3d.assembly("barrel_water_butt", *parts)
