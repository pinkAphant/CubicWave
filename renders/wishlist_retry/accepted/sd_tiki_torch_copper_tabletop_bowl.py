"""Hammered copper tabletop tiki torch with brass snuffer cap."""
import sand3d as s3d

COPPER = ("copper", "#C46D3B")
BRASS = ("brass", "#D4A23E")
WICK = ("plastic", "#2B2B2E")
FLAME = ("light", "#FF9828")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("copper_vessel", 120, 130, d2=180), *COPPER), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wick_stem", 16, 40), *WICK), z=130))
        parts.append(s3d.at(s3d.material(s3d.cone("flame", 44, 70, d2=0), *FLAME), z=170))
    parts.append(s3d.at(s3d.material(s3d.box("brass_snuffer_cap", 56, 56, 10), *BRASS), x=68, z=110))
    return s3d.assembly("sd_tiki_torch_copper_tabletop_bowl", *parts)
