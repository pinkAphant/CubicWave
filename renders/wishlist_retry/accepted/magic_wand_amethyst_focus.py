"""Amethyst Focus Rod 86x86x410 mm: faceted steel octagonal shaft, leather grip, glowing amethyst tip."""
import sand3d as s3d

STEEL = ("steel", "#2e323c")
LEATHER = ("leather", "#44281c")
AMETHYST = ("light", "#b858ff")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("wand_pommel", 34, 24), z=0), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("wand_shaft", 22, 290), z=24), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("grip_leather", 30, 110), z=90), *LEATHER))
        parts.append(s3d.material(s3d.at(s3d.cylinder("collar_ring", 36, 18), z=314), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cone("amethyst_tip", 48, 78, d2=0), z=332), *AMETHYST))
    return s3d.assembly("magic_wand_amethyst_focus", *parts)
