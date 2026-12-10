"""Enamel white and sky blue rooftop parapet corner finial with lightning rod spire."""
import sand3d as s3d

WHITE = ("painted_metal", "#E6EAEE")
BLUE = ("painted_metal", "#4A90C2")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("finial_base", 220, 120), *WHITE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_stem", 110, 480), *BLUE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_collar", 180, 60), *WHITE), z=600))
        parts.append(s3d.at(s3d.material(s3d.cone("finial_spire", 140, 620, d2=16), *BLUE), z=660))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_orb", 90), *COPPER), z=1280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lightning_rod", 24, 230), *COPPER), z=1370))
    return s3d.assembly("roof_wht_parapet_finial", *parts)
