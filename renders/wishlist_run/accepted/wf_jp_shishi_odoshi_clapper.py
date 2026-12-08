"""Japanese bamboo shishi-odoshi garden water clapper seated at z=0."""
import sand3d as s3d

BAMBOO = ("pine", "#8FA658")
ROCK = ("rock", "#5A5E5A")
WATER = ("water", "#4A7888")


def build():
    parts = []
    # Mossy rock basin at z=0..180
    basin = s3d.chamfer(s3d.box("rock_basin", 480, 480, 180), 24)
    basin_cut = s3d.at(s3d.box("basin_cavity", 360, 360, 120), z=60)
    parts.append(s3d.material(s3d.cut(basin, basin_cut), *ROCK))

    # Water surface inside basin
    parts.append(s3d.at(s3d.material(s3d.box("basin_water", 340, 340, 24), *WATER), z=60))

    # Stone support post for pivot
    parts.append(s3d.at(s3d.material(s3d.box("pivot_post", 90, 90, 260), *ROCK), x=140, z=180))

    # Pivoted rocking bamboo tube (hollowed cylinder)
    with s3d.facets(12):
        tube_outer = s3d.at(s3d.cylinder("clapper_tube", 110, 420), ry=90, x=-210, z=480)
        tube_cut = s3d.at(s3d.cylinder("clapper_bore", 84, 440), ry=90, x=-220, z=480)
        tube = s3d.cut(tube_outer, tube_cut)
        parts.append(s3d.material(tube, *BAMBOO))

        # Bamboo inflow spout pipe
        spout = s3d.at(s3d.cylinder("bamboo_spout", 76, 320), ry=90, x=180, z=560)
        parts.append(s3d.material(spout, *BAMBOO))

    return s3d.assembly("wf_jp_shishi_odoshi_clapper", *parts)
