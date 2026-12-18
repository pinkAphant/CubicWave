"""Rooftop industrial brass_heritage parapet finial seated at z=0: aged brass (#b88f38) and cast iron (#2b2d30) ornate rooftop parapet corner finial with lightning rod spire. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BRASS = ("brass", "#B88F38")
IRON = ("painted_metal", "#2B2D30")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("finial_base", 240, 120), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_stem", 110, 960), *BRASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_orb", 220), *BRASS), z=1080))
        parts.append(s3d.at(s3d.material(s3d.cone("finial_spire", 110, 400, d2=12), *IRON), z=1300))
    return s3d.assembly("roof_brs_parapet_finial", *parts)
