"""Stylized low-poly graduation gear (campus flagpole) seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#D4A83A")
OAK = ("oak", "#865A34")
FABRIC = ("fabric", "#204888")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ceremonial_base", 620, 120), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_collar", 220, 80), *BRASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oak_staff", 64, 2670), *OAK), z=200))
        parts.append(s3d.at(s3d.material(s3d.sphere("eagle_finial", 80), *BRASS), z=2870))
    parts.append(s3d.at(s3d.material(s3d.box("draped_banner", 360, 24, 960), *FABRIC), x=200, z=1820))
    parts.append(s3d.at(s3d.material(s3d.box("banner_crossbar", 420, 32, 32), *STEEL), x=200, z=2780))
    return s3d.assembly("ev_graduation_gear_campus_flagpole", *parts)
