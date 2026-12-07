"""Rellekka open-top pickled herring brine vat (640x640x840mm)."""
import sand3d as s3d

WOOD_MAT = ('pine', '#967144')
HOOP_MAT = ('steel', '#454A52')
ACCENT_MAT = ('water', '#3B86A8')


def build():
    parts = []
    with s3d.facets(20):
        lower = s3d.cone("barrel_lower", 537, 420, 640)
        upper = s3d.at(s3d.cone("barrel_upper", 640, 420, 537), z=420)
        parts.extend([s3d.material(lower, *WOOD_MAT), s3d.material(upper, *WOOD_MAT)])
        for i, (hz, r_d) in enumerate(((90, 559), (285, 628), (554, 628), (750, 559))):
            hoop = s3d.at(s3d.torus("barrel_hoop_%d" % i, r_d, 26), z=hz)
            parts.append(s3d.material(hoop, *HOOP_MAT))
        rim = s3d.at(s3d.tube("vat_rim", 547, 473, 60), z=820)
        liq = s3d.at(s3d.cylinder("vat_contents", 467, 32), z=830)
        parts.extend([s3d.material(rim, *WOOD_MAT), s3d.material(liq, *ACCENT_MAT)])
    return s3d.assembly("barrel_pickled_herring", *parts)
