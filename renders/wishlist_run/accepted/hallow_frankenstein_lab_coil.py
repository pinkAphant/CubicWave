"""Mad-scientist Tesla coil & knife-switch tower seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#4A2C1A")
BRASS = ("brass", "#C99B45")
COPPER = ("copper", "#B45309")
CHROME = ("chrome", "#DCE2E8")
ARC = ("light", "#38BDF8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("oak_base", 420, 420, 240), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("knife_switch", 48, 120), *BRASS), x=-120, y=-220, z=120, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("secondary_coil", 160, 320), *COPPER), z=240))
        parts.append(s3d.at(s3d.material(s3d.torus("spun_toroid", 260, 80), *CHROME), z=620))
        parts.append(s3d.at(s3d.material(s3d.sphere("arc_orb", 120), *ARC), z=780))
    return s3d.assembly("hallow_frankenstein_lab_coil", *parts)
