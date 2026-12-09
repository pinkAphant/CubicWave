"""Tabletop wooden tree stand suspending a fleece bonding pouch."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
VELVET = ("velvet", "#4A6FA5")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_base", 140, 24), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_post", 28, 256), *OAK), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("branch_hook", 20, 110), *OAK), x=0, y=0, z=260, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("pouch_body", 110), *VELVET), x=80, z=110))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pouch_neck", 44, 40), *VELVET), x=80, z=200))
        parts.append(s3d.at(s3d.material(s3d.torus("drawstring_cord", 48, 10), *BRASS), x=80, z=220))
    return s3d.assembly("pet_sugar_glider_pouch_stand", *parts)
