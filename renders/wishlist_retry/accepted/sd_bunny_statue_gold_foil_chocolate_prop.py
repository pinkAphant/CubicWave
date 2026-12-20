"""Oversized gold-foil chocolate bunny prop on a red base disc."""
import sand3d as s3d

GOLD = ("glossy_plastic", "#D8A428")
RED = ("painted_metal", "#C82238")
FABRIC = ("fabric", "#C82238")
BRASS = ("brass", "#FFE066")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_disc", 320, 24), *RED), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_body", 220), *GOLD), z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_head", 150), *GOLD), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ear_left", 44, 220), *GOLD), x=-42, z=330))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ear_right", 44, 220), *GOLD), x=42, z=330))
        parts.append(s3d.at(s3d.material(s3d.cylinder("collar_ribbon", 160, 24), *FABRIC), z=210))
        parts.append(s3d.at(s3d.material(s3d.sphere("bell", 48), *BRASS), y=-82, z=190))
    return s3d.assembly("sd_bunny_statue_gold_foil_chocolate_prop", *parts)
