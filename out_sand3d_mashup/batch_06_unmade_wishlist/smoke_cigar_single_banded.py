"""Hand-rolled dark maduro cigar with embossed gold/red band and rounded cap (156x24x24 mm)."""
import sand3d as s3d

LEAF = ("bark", "#5C331A")
BAND = ("brass", "#E0B43E")
RED = ("fabric", "#B81D24")
ASH = ("concrete", "#9A9E9E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cigar_body", 22, 134), *LEAF), x=-72, z=11, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("cigar_cap", 22), *LEAF), x=62, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cigar_band", 23, 18), *BAND), x=24, z=11, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cigar_ribbon", 23.5, 10), *RED), x=28, z=11, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cigar_ash", 21, 10), *ASH), x=-82, z=11, ry=90))
    return s3d.assembly("smoke_cigar_single_banded", *parts)
