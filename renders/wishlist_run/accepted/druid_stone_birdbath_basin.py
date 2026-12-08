"""Mossy stone druid birdbath with fluted pedestal and water-filled basin."""
import sand3d as s3d

ROCK = ("rock", "#7C807C")
MOSS = ("moss", "#4A7C3A")
WATER = ("water", "#58B8D8")


def build():
    parts = []
    with s3d.facets(12):
        # Fluted rock pedestal seated at z=0
        base = s3d.at(s3d.cylinder("pedestal_base", 420, 80), z=0)
        shaft = s3d.at(s3d.cylinder("pedestal_shaft", 220, 560), z=80)
        collar = s3d.at(s3d.cylinder("pedestal_collar", 320, 60), z=640)
        parts.extend([
            s3d.material(base, *ROCK),
            s3d.material(shaft, *ROCK),
            s3d.material(collar, *ROCK),
        ])

        # Moss base ring around pedestal foot
        moss_ring = s3d.at(s3d.tube("moss_base_ring", 460, 400, 40), z=0)
        parts.append(s3d.material(moss_ring, *MOSS))

        # Shallow scalloped basin (hollowed cylinder)
        basin_outer = s3d.at(s3d.cylinder("birdbath_basin", 680, 240), z=700)
        basin_cut = s3d.at(s3d.cylinder("basin_cavity", 580, 200), z=760)
        basin = s3d.cut(basin_outer, basin_cut)
        parts.append(s3d.material(basin, *ROCK))

        # Water surface inside basin
        water = s3d.at(s3d.cylinder("basin_water", 570, 120), z=760)
        parts.append(s3d.material(water, *WATER))

    return s3d.assembly("druid_stone_birdbath_basin", *parts)
