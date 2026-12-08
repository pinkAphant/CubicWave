"""Ribbed silk teardrop lantern with brass collars and golden tassel."""
import sand3d as s3d

FABRIC = ("fabric", "#D62828")
BRASS = ("brass", "#D6A84A")
TASSEL = ("fabric", "#E0A82E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bottom_brass_collar", 120, 24), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("scarlet_silk_globe", 360), *FABRIC), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_brass_collar", 120, 24), *BRASS), z=384))
        parts.append(s3d.at(s3d.material(s3d.cone("golden_tassel", 48, 120, d2=12), *TASSEL), z=400))
    return s3d.assembly("wf_lny_lantern_silk_teardrop", *parts)
