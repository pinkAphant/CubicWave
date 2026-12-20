"""Standing lounge `brass` (#c29a3e) pedestal ashtray seated at z=0 with weighted dome base, fluted column, and top snuffer grille."""
import sand3d as s3d

BRASS = ("brass", "#c29a3e")
STEEL = ("brushed_steel", "#a8b0b8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("weighted_dome_base", 260, 48, d2=200), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fluted_column", 48, 620), *BRASS), z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_grille", 180, 16), *BRASS), z=668))
        parts.append(s3d.at(s3d.material(s3d.cylinder("snuffer_cap", 44, 56), *STEEL), z=684))
    return s3d.assembly("ashtray_pedestal_floor", *parts)
