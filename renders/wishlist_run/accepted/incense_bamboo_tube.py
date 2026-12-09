"""Horizontal split pine bamboo incense box seated at z=0 with perforated brass inlay top and end-cap slide."""
import sand3d as s3d

PINE = ("pine", "#B48C54")
BRASS = ("brass", "#D8A84E")
CERAMIC = ("ceramic", "#F4F0E6")


def build():
    parts = []
    # Horizontal split bamboo/pine incense box (240 x 48 x 48)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bamboo_base", 48, 240), *PINE), y=24, z=24, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_inlay", 42, 180), *BRASS), x=-90, y=24, z=24, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ceramic_cap", 44, 24), *CERAMIC), x=96, y=24, z=24, ry=90))
    return s3d.assembly("incense_bamboo_tube", *parts)
