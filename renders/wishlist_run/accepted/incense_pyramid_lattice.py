"""Pierced `copper` (#bc7642) pyramid cone incense burner seated at z=0 with removable base plate and vented apex."""
import sand3d as s3d

COPPER = ("copper", "#BC7642")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_plate", 96, 10), *COPPER), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("pyramid_cone", 88, 104, d2=12), *COPPER), z=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("apex_cap", 16, 10), *BRASS), z=114))
    return s3d.assembly("incense_pyramid_lattice", *parts)
