"""mon_fountain_octagonal_town — 3000x3000x2100 mm compact octagonal town-square fountain.

8-facet concrete rim on a plinth step, water-filled basin, central 8-facet marble
column carrying a wide flared marble basin cone with a brass spout cluster.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#8f8f88")
MARBLE = ("marble", "#d8d4c8")
WATER = ("water", "#3f7f9a")
BRASS = ("brass", "#c99b45")


def build():
    with s3d.facets(8):
        plinth = s3d.material(
            s3d.at(s3d.cylinder("plinth_step", 3000, 140), z=0), *CONCRETE)
        rim = s3d.material(
            s3d.at(s3d.tube("basin_rim", 2700, 2200, 520), z=140), *CONCRETE)
        water = s3d.material(
            s3d.at(s3d.cylinder("basin_water", 2200, 300), z=150), *WATER)
        column = s3d.material(
            s3d.at(s3d.cylinder("marble_column", 460, 1310), z=120), *MARBLE)
        basin = s3d.material(
            s3d.at(s3d.cone("basin_cone", 400, 280, d2=1400), z=1300), *MARBLE)
        basin_rim = s3d.material(
            s3d.at(s3d.torus("basin_cone_rim", 1400, 60), z=1580), *MARBLE)

    # brass spout pipe cluster rising to z=2100
    with s3d.facets(10):
        spout_c = s3d.material(s3d.at(s3d.cylinder("spout_center", 60, 600), z=1500), *BRASS)
        spout_l = s3d.material(s3d.at(s3d.cylinder("spout_left", 40, 440), x=-150, z=1500), *BRASS)
        spout_r = s3d.material(s3d.at(s3d.cylinder("spout_right", 40, 440), x=150, z=1500), *BRASS)
        nozzle = s3d.material(s3d.at(s3d.sphere("spout_nozzle", 96), z=2004), *BRASS)

    return s3d.assembly(
        "mon_fountain_octagonal_town",
        plinth, rim, water, column, basin, basin_rim, spout_c, spout_l, spout_r, nozzle,
    )
