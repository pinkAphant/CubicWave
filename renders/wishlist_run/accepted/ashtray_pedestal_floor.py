"""Standing lounge brass pedestal ashtray seated at z=0 with weighted dome base, fluted column, and top snuffer grille."""
import sand3d as s3d

BRASS = ("brass", "#C29A3E")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.dome("weighted_dome_base", 260, 48), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fluted_column", 48, 620), *BRASS), z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("snuffer_grille", 140, 72), *BRASS), z=668))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"grille_bar_{i}", 120, 10, 10), *STEEL), z=730, rz=i * 30))
    return s3d.assembly("ashtray_pedestal_floor", *parts)
