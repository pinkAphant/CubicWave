"""Matte black club queue stanchion seated at z=0 with top cassette housing and extended fabric belt."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
BELT = ("fabric", "#C92A7A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stanchion_base", 340, 48), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stanchion_post", 56, 820), *STEEL), z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stanchion_cassette", 110, 72), *STEEL), z=868))
    parts.append(s3d.at(s3d.material(s3d.box("retract_belt", 220, 12, 48), *BELT), x=-166, z=880))
    return s3d.assembly("vip_stanchion_retract_belt", *parts)
