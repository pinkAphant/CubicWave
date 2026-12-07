"""Ribbed ceramic match striker jar filled with long wooden fireplace matches (76x76x120 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#EAE4D8")
WOOD = ("pine", "#D9B378")
TIP = ("glossy_plastic", "#D42626")


def build():
    parts = []
    with s3d.facets(12):
        prof = s3d.poly([(0, 0), (34, 0), (38, 40), (32, 76), (26, 76), (30, 40), (26, 8), (0, 8)])
        parts.append(s3d.material(s3d.revolve("striker_jar", prof), *CERAMIC))
    for i, (mx, my, rx, ry) in enumerate(((-8, -6, 6, -8), (6, 8, -8, 10), (0, -8, 10, 6), (-10, 6, -6, -10), (10, -4, 8, 8))):
        parts.append(s3d.at(s3d.material(s3d.box(f"long_match_{i}", 4, 4, 96), *WOOD), x=mx, y=my, z=14, rx=rx, ry=ry))
        with s3d.facets(6):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"long_tip_{i}", 8), *TIP), x=mx + ry * 1.4, y=my - rx * 1.4, z=108))
    return s3d.assembly("smoke_match_striker_ceramic", *parts)
