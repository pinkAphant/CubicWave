"""Turned oak sock-darning mushroom with domed cap and tapered handle."""
import sand3d as s3d

OAK = ("oak", "#9A6E40")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_foot", 24, 12), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("tapered_handle", 24, 56, d2=18), *OAK), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap_neck", 28, 16), *OAK), z=68))
        parts.append(s3d.at(s3d.material(s3d.dome("domed_cap", 64, 28), *OAK), z=84))
    return s3d.assembly("darning_mushroom_wood", *parts)
