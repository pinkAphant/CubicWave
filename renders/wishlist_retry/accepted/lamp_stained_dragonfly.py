"""Tiffany-inspired miniature table lamp with fluted brass base and mosaic dome."""
import sand3d as s3d

BRASS = ("brass", "#7A5E36")
GLASS_TEAL = ("glass", "#48A8B8")
GLASS_AMBER = ("glass", "#E07A38")
GLASS_CREAM = ("glass", "#F2E6C8")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_foot", 235, 24), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_flute_1", 180, 100), *BRASS), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_collar", 150, 24), *BRASS), z=124))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shade_collar", 160, 24), *BRASS), z=148))
        parts.append(s3d.at(s3d.material(s3d.cone("mosaic_shade_lower", 235, 110, d2=170), *GLASS_TEAL), z=172))
        parts.append(s3d.at(s3d.material(s3d.cone("mosaic_shade_upper", 170, 78, d2=100), *GLASS_AMBER), z=282))
        parts.append(s3d.at(s3d.material(s3d.dome("mosaic_shade_crown", 100, 24), *GLASS_CREAM), z=336))
    return s3d.assembly("lamp_stained_dragonfly", *parts)
