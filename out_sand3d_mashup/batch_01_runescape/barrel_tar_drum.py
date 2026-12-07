"""Lumbridge Swamp pitch-tar barrel with overflowing black rim (600x600x840mm)."""
import sand3d as s3d

WOOD_MAT = ('bark', '#4D3B2B')
HOOP_MAT = ('steel', '#323438')
ACCENT_MAT = ('rubber', '#1C1D20')


def build():
    parts = []
    with s3d.facets(20):
        lower = s3d.cone("barrel_lower", 504, 420, 600)
        upper = s3d.at(s3d.cone("barrel_upper", 600, 420, 504), z=420)
        parts.extend([s3d.material(lower, *WOOD_MAT), s3d.material(upper, *WOOD_MAT)])
        for i, (hz, r_d) in enumerate(((90, 525), (285, 588), (554, 588), (750, 525))):
            hoop = s3d.at(s3d.torus("barrel_hoop_%d" % i, r_d, 26), z=hz)
            parts.append(s3d.material(hoop, *HOOP_MAT))
        rim = s3d.at(s3d.tube("vat_rim", 514, 440, 60), z=820)
        liq = s3d.at(s3d.cylinder("vat_contents", 434, 32), z=830)
        parts.extend([s3d.material(rim, *WOOD_MAT), s3d.material(liq, *ACCENT_MAT)])
    return s3d.assembly("barrel_tar_drum", *parts)
