"""Elven Silver Moon Circlet with sapphire tear-drop crest."""
import sand3d as s3d

CHROME = ("chrome", "#DCE4EC")
SAPPHIRE = ("light", "#68E8FF")


def build():
    parts = []
    with s3d.facets(8):
        band = s3d.material(s3d.tube("circlet_brow_band", 220, 196, 68), *CHROME)
        parts.append(s3d.at(band, z=0))
        crest = s3d.material(s3d.cone("sapphire_tear_crest", 48, 72, d2=8), *SAPPHIRE)
        parts.append(s3d.at(crest, y=-98, z=68))
    return s3d.assembly("rpg_helm_elven_circlet", *parts)
