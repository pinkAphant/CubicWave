"""Mossy stone druid birdbath with fluted pedestal and water-filled basin."""
import sand3d as s3d

ROCK = ("rock", "#7C807C")
MOSS = ("moss", "#4A7C3A")
WATER = ("water", "#58B8D8")


def build():
    parts = []
    with s3d.facets(12):
        # Fluted rock pedestal seated at z=0
        plinth = s3d.at(s3d.material(s3d.cylinder("pedestal_plinth", 420, 90), *ROCK), z=0)
        moss_ring = s3d.at(s3d.material(s3d.cylinder("moss_base_ring", 440, 40), *MOSS), z=90)
        shaft = s3d.at(s3d.material(s3d.cylinder("fluted_pedestal_shaft", 220, 560), *ROCK), z=130)
        parts.extend([plinth, moss_ring, shaft])

        # Shallow scalloped basin with carved water cavity
        basin_outer = s3d.at(s3d.material(s3d.cylinder("basin_outer", 680, 250), *ROCK), z=690)
        basin_cav = s3d.at(s3d.cylinder("basin_cavity", 560, 200), z=760)
        basin = s3d.cut(basin_outer, basin_cav)
        parts.append(basin)

        # Water fill inside basin
        water = s3d.at(s3d.material(s3d.cylinder("basin_water", 550, 120), *WATER), z=760)
        parts.append(water)

    return s3d.assembly("druid_stone_birdbath_basin", *parts)
