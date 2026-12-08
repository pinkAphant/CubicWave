"""Boat/car dashboard fabric beanbag-base ashtray seated at z=0 topped with a chrome wind-guard cup."""
import sand3d as s3d

FABRIC = ("fabric", "#8C3228")
CHROME = ("chrome", "#C0C8D0")


def build():
    parts = []
    with s3d.facets(12):
        # Fabric beanbag base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("beanbag_base", 148, 24), *FABRIC), z=0)
        parts.append(base)

        # Hollowed chrome wind-guard cup seated on base at z=24
        cup_outer = s3d.at(s3d.material(s3d.cylinder("chrome_cup", 124, 42), *CHROME), z=24)
        cup_cut = s3d.at(s3d.cylinder("cup_cavity", 104, 34), z=32)
        cup = s3d.cut(cup_outer, cup_cut)
        parts.append(cup)

    return s3d.assembly("ashtray_beanbag_base", *parts)
