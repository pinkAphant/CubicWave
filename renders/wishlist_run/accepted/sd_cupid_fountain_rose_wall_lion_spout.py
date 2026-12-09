"""Freestanding romantic wall fountain with arched stele, heart-wreath spout, and half-round basin."""
import sand3d as s3d

CONCRETE = ("concrete", "#D6D0C4")
BRASS = ("brass", "#C99A3B")
WATER = ("water", "#6AC4E2")


def build():
    parts = []
    # Plinth base seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("fountain_plinth", 780, 440, 120), *CONCRETE), z=0)
    parts.append(plinth)

    # Arched concrete stele (z=120..1280)
    stele = s3d.at(s3d.material(s3d.box("arched_stele", 680, 180, 1160), *CONCRETE), y=120, z=120)
    parts.append(stele)

    # Half-round basin projecting forward from stele (y=-220..+30)
    basin_outer = s3d.at(s3d.material(s3d.box("basin_outer", 620, 250, 220), *CONCRETE), y=-95, z=120)
    basin_cut = s3d.at(s3d.box("basin_cavity", 540, 190, 180), y=-95, z=160)
    basin = s3d.cut(basin_outer, basin_cut)
    parts.append(basin)

    # Water pool inside basin
    pool = s3d.at(s3d.material(s3d.box("basin_water", 530, 180, 110), *WATER), y=-95, z=160)
    parts.append(pool)

    # Brass heart-wreath spout mounted on stele front (y=30)
    wreath = s3d.at(s3d.material(s3d.box("heart_wreath_spout", 180, 40, 180), *BRASS), y=10, z=780)
    heart = s3d.at(s3d.material(s3d.box("spout_heart", 90, 40, 90), *BRASS), y=-10, z=820)
    parts.extend([wreath, heart])

    # Water stream falling from spout into basin
    stream = s3d.at(s3d.material(s3d.box("water_stream", 40, 40, 560), *WATER), y=-10, z=220)
    parts.append(stream)

    return s3d.assembly("sd_cupid_fountain_rose_wall_lion_spout", *parts)
