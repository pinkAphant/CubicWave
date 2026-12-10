"""Rooftop industrial brass_heritage exhaust hood duct seated at z=0: aged brass (#b88f38) and cast iron (#2b2d30) commercial kitchen rooftop exhaust fan mushroom hood with elbow duct. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BRASS = ("brass", "#B88F38")
IRON = ("steel", "#2B2D30")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("duct_pipe", 320, 1080), *BRASS), x=-220, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_cap", 620, 180), *BRASS), x=-220, z=1080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_collar", 380, 140), *IRON), x=-220, z=1260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("elbow_duct", 280, 620), *BRASS), x=-220, y=0, z=1120, ry=90))
    return s3d.assembly("roof_brs_exhaust_hood_duct", *parts)
