"""Mid-century `brass` (#c49c42) and `painted_metal` (#38688c) world-globe desk lighter seated at z=0 on pedestal ring with top striker insert."""
import sand3d as s3d

BRASS = ("brass", "#c49c42")
BLUE = ("painted_metal", "#38688c")
STEEL = ("brushed_steel", "#b8c0c8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_ring", 88, 12), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("globe_body", 76, 76), *BLUE), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("striker_collar", 44, 14), *BRASS), z=88))
        parts.append(s3d.at(s3d.material(s3d.cylinder("striker_wheel", 24, 16), *STEEL), z=102))
    return s3d.assembly("lighter_globe_tabletop", *parts)
