"""Tiffany-inspired miniature table lamp with fluted brass base and leaded mosaic dome."""
import sand3d as s3d

BRASS = ("brass", "#7A5E36")
GLASS_TEAL = ("glass", "#48A8B8")
GLASS_AMBER = ("glass", "#E07A38")
LEAD = ("steel", "#363A40")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fluted_base", 150, 24), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_collar", 110, 18), *BRASS), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stem", 28, 180), *BRASS), z=42))
        parts.append(s3d.at(s3d.material(s3d.cone("shade_collar", 110, 24, d2=190), *LEAD), z=222))
        parts.append(s3d.at(s3d.material(s3d.cone("mosaic_dome", 190, 114, d2=110), *GLASS_TEAL), z=246))
        parts.append(s3d.at(s3d.material(s3d.cone("amber_crown", 110, 24, d2=60), *GLASS_AMBER), z=336))
    return s3d.assembly("lamp_stained_dragonfly", *parts)
