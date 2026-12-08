"""Brass Diving Helmet Plinth 480x480x1080 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#684428")
COPPER = ("copper", "#C8723A")
BRASS = ("brass", "#E2B44C")
GLASS = ("glass", "#D8F0F2")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_base", 480, 80), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_col", 260, 560), *OAK), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_cap", 420, 60), *OAK), z=640))
        parts.append(s3d.at(s3d.material(s3d.cylinder("helmet_collar", 340, 60), *BRASS), z=700))
        parts.append(s3d.at(s3d.material(s3d.sphere("helmet_dome", 320), *COPPER), z=760))
        parts.append(s3d.at(s3d.material(s3d.cylinder("porthole_glass", 140, 24), *GLASS), y=-150, z=880, rx=90))
    return s3d.assembly("pirate_diving_helmet_plinth", *parts)
