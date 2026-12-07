"""Wall-mounted civic marble drinking fountain (960x580x1420 mm): chamfered marble
backplate flush to y=0, tapered corbel leg, half-octagonal catch basin with water
pool, faceted lion-head mane plaque and downward brass spout."""
import sand3d as s3d

MARBLE = ("marble", "#D8D2C4")
BRASS = ("brass", "#C9963B")
WATER = ("water", "#3E7FA6")

W, D, H = 960, 580, 1420
PLATE_T = 120
BASIN_Z, BASIN_H, BASIN_D = 720, 200, 780
BASIN_Y = 190  # basin center: outer edge reaches y=580


def build():
    backplate = s3d.at(s3d.chamfer(s3d.box("marble_backplate", W, PLATE_T, H), 20), y=PLATE_T / 2, z=0)
    backplate = s3d.material(backplate, *MARBLE)

    # tapered corbel leg under the basin
    corbel = s3d.loft("corbel_leg",
                      s3d.at(s3d.rect(420, 300), z=0),
                      s3d.at(s3d.rect(560, 420), z=BASIN_Z))
    corbel = s3d.at(corbel, y=270)
    corbel = s3d.material(corbel, *MARBLE)

    # half-octagonal catch basin, hollowed, front of backplate
    with s3d.facets(8):
        basin = s3d.cylinder("catch_basin", BASIN_D, BASIN_H)
    basin = s3d.at(basin, x=0, y=BASIN_Y, z=BASIN_Z)
    basin = s3d.cut(basin, s3d.at(s3d.box("basin_half_cut", BASIN_D + 40, 400, BASIN_H + 40),
                                  x=0, y=PLATE_T - 200, z=BASIN_Z - 20))
    with s3d.facets(8):
        inner = s3d.cylinder("basin_cavity", BASIN_D - 140, BASIN_H - 60)
    basin = s3d.cut(basin, s3d.at(inner, x=0, y=BASIN_Y, z=BASIN_Z + 60))
    basin = s3d.material(basin, *MARBLE)

    with s3d.facets(12):
        pool = s3d.cylinder("water_pool", BASIN_D - 220, 24)
    pool = s3d.at(pool, x=0, y=BASIN_Y, z=BASIN_Z + 50)
    pool = s3d.cut(pool, s3d.at(s3d.box("pool_half_cut", BASIN_D, 400, 60),
                                x=0, y=PLATE_T - 204, z=BASIN_Z + 40))
    pool = s3d.material(pool, *WATER)

    # blunt-faceted lion mane plaque on the backplate face
    with s3d.facets(10):
        mane = s3d.dome("lion_mane_plaque", 320, 100)
    mane = s3d.at(mane, rx=-90, x=0, y=PLATE_T, z=1160)
    mane = s3d.material(mane, *MARBLE)
    with s3d.facets(8):
        muzzle = s3d.sphere("lion_muzzle", 110)
    muzzle = s3d.at(muzzle, x=0, y=PLATE_T + 110, z=1160)
    muzzle = s3d.material(muzzle, *MARBLE)

    # brass spout angled downward from the muzzle toward the water
    with s3d.facets(8):
        spout = s3d.cylinder("brass_spout", 42, 220)
    spout = s3d.at(spout, rx=-115, x=0, y=80, z=1020)
    spout = s3d.material(spout, *BRASS)

    return s3d.assembly("mon_fountain_wall_lion_basin",
                        backplate, corbel, basin, pool, mane, muzzle, spout)
