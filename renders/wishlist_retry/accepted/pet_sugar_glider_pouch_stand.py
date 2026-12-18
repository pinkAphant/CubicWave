"""Tabletop wooden tree stand suspending a fleece bonding pouch."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
VELVET = ("velvet", "#4A6FA5")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("tree_base", 140, 24), *OAK), z=0)
        trunk = s3d.at(s3d.material(s3d.cylinder("tree_trunk", 36, 210), *OAK), z=24)
        hook = s3d.at(s3d.material(s3d.cylinder("branch_hook", 24, 110), *OAK), x=0, y=0, z=220, ry=90)
        parts.extend([base, trunk, hook])

        # Suspended drawstring fleece pouch
        pouch = s3d.at(s3d.material(s3d.cylinder("fleece_pouch", 104, 110), *VELVET), x=80, z=100)
        collar = s3d.at(s3d.material(s3d.cylinder("pouch_collar", 112, 24), *VELVET), x=80, z=206)
        cord = s3d.at(s3d.material(s3d.cylinder("drawstring_cord", 14, 44), *BRASS), x=80, z=226)
        parts.extend([pouch, collar, cord])

    return s3d.assembly("pet_sugar_glider_pouch_stand", *parts)
