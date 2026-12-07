"""Glazed ceramic round ashtray with four cigarette notches and resting cigar (140x140x36 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#2E5B68")
LEAF = ("bark", "#5C331A")
ASH = ("concrete", "#9A9E9E")


def build():
    parts = []
    with s3d.facets(12):
        prof = s3d.poly([(0, 0), (64, 0), (68, 32), (56, 32), (50, 10), (0, 10)])
        parts.append(s3d.material(s3d.revolve("ceramic_ashtray", prof), *CERAMIC))
        parts.append(s3d.at(s3d.material(s3d.cylinder("resting_cigar", 16, 95), *LEAF), x=-12, y=-24, z=26, ry=78, rz=20))
        parts.append(s3d.at(s3d.material(s3d.sphere("ash_pile", 18), *ASH), x=14, y=10, z=10))
    return s3d.assembly("smoke_ashtray_ceramic_round", *parts)
