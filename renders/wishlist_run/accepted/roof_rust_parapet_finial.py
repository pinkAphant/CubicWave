"""Rooftop industrial rusted_ind parapet corner finial with lightning rod spire."""
import sand3d as s3d

RUST = ("steel", "#8A432B")
SLATE = ("steel", "#4F565E")
BRASS = ("brass", "#C99A3E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_plinth", 220, 120), *SLATE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_collar", 160, 80), *RUST), z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_orb", 180), *BRASS), z=200))
        parts.append(s3d.at(s3d.material(s3d.cone("lightning_spire", 60, 1320, d2=10), *SLATE), z=380))
    return s3d.assembly("roof_rust_parapet_finial", *parts)
