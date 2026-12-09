"""Freestanding heavy boxing punching bag on weighted pedestal (580x580x1720 mm)."""
import sand3d as s3d

PLASTIC = ("plastic", "#1E2024")
RUBBER = ("rubber", "#2C3036")
LEATHER = ("leather", "#B81D24")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("weighted_base", 580, 120), *PLASTIC))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_collar", 140, 160), *RUBBER), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("striking_column", 420, 1440), *LEATHER), z=280))
    return s3d.assembly("hobby_punching_bag_freestanding", *parts)
