"""Fluted cast-stone garden birdbath pedestal with shallow water basin (480x480x760 mm)."""
import sand3d as s3d

STONE = ("concrete", "#C8C4BC")
WATER = ("water", "#9BE0FA")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("pedestal_base", 480, 80), *STONE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_collar", 320, 60), *STONE), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("baluster_column", 180, 420), *STONE), z=140))
        parts.append(s3d.at(s3d.material(s3d.cone("bowl_flare", 180, 120, d2=480), *STONE), z=560))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_pool", 420, 20), *WATER), z=680))
    return s3d.assembly("cozy_birdbath_pedestal_stone", *parts)
