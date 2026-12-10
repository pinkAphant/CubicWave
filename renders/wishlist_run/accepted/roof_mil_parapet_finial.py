"""Rooftop industrial military_od parapet corner finial with lightning rod spire."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4E5D3C")
GUNMETAL = ("steel", "#3A3F45")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_plinth", 220, 120), *GUNMETAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_drum", 160, 420), *OLIVE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("finial_cap", 180, 260, d2=40), *GUNMETAL), z=540))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_orb", 90), *BRASS), z=780))
        parts.append(s3d.at(s3d.material(s3d.cone("lightning_spire", 40, 730, d2=8), *GUNMETAL), z=870))
    return s3d.assembly("roof_mil_parapet_finial", *parts)
