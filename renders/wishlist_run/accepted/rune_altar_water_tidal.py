"""Tidal Water Rune Altar with translucent water basin, wave block, coral horns, and glowing droplet."""
import sand3d as s3d

ROCK_MAT = ('rock', '#6E7A82')
WATER_MAT = ('water', '#2E8BC0')
CORAL_MAT = ('ceramic', '#48C4C8')
GLOW_MAT = ('light', '#5CE8FF')


def build():
    parts = []
    # Octagonal moss-rimmed rock basin base (1300 x 1250 x 420)
    with s3d.facets(8):
        basin_outer = s3d.at(s3d.cylinder("basin_outer", 1300, 420), z=0)
        basin_cut = s3d.at(s3d.cylinder("basin_cut", 1040, 320), z=120)
        basin = s3d.material(s3d.cut(basin_outer, basin_cut), *ROCK_MAT)
        water_pool = s3d.at(s3d.cylinder("water_pool", 1040, 220), z=120)
        parts.extend([basin, s3d.material(water_pool, *WATER_MAT)])

    # Carved wave-scroll altar block (z = 420 .. 920)
    altar_block = s3d.at(s3d.chamfer(s3d.box("wave_altar_block", 560, 480, 500), 24), z=420)
    parts.append(s3d.material(altar_block, *ROCK_MAT))

    # Twin coral-like ceramic side horns (z = 420 .. 1380)
    with s3d.facets(6):
        for side, sx in [("left", -380), ("right", 380)]:
            horn = s3d.at(s3d.cone(f"coral_horn_{side}", 180, 960, d2=48), x=sx, z=420)
            parts.append(s3d.material(horn, *CORAL_MAT))

    # Glowing water droplet core (z = 920 .. 1380)
    with s3d.facets(8):
        droplet = s3d.at(s3d.sphere("tidal_droplet_core", 320), z=920)
        parts.append(s3d.material(droplet, *GLOW_MAT))

    return s3d.assembly("rune_altar_water_tidal", *parts)
