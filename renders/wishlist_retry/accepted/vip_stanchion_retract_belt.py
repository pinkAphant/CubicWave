"""Matte black club queue stanchion seated at z=0 with top cassette housing and extended fabric belt."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
BELT = ("fabric", "#C92A7A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stanchion_base", 340, 44), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stanchion_post", 56, 856), *STEEL), z=44))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stanchion_collar", 76, 24), *STEEL), z=820))
        parts.append(s3d.at(s3d.material(s3d.cylinder("belt_cassette", 110, 80), *STEEL), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("retract_belt", 420, 12, 48), *BELT), x=230, z=876))
    return s3d.assembly("vip_stanchion_retract_belt", *parts)
