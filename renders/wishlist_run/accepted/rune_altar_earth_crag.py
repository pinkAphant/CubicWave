"""Crag Earth Rune Altar — 1400x1300x1320 mm, rough terraced boulder plinth with moss,
slanted monolith altar table, glowing earth-rune inlay, four flanking standing stones."""
import sand3d as s3d

ROCK = ("rock", "#6B6358")
MOSS = ("moss", "#4A7C3A")
RUNE = ("light", "#8CE840")


def build():
    parts = []
    with s3d.facets(6):
        plinth = s3d.at(s3d.material(s3d.cylinder("crag_plinth", 1400, 320), *ROCK), z=0)
        parts.append(plinth)
        for i, (mx, my) in enumerate(((420, 260), (-380, 300), (60, -420))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"moss_tuft_{i}", 260), *MOSS),
                                x=mx, y=my, z=280))
        # slanted monolith altar table
        parts.append(s3d.at(s3d.material(s3d.box("altar_table", 760, 560, 420), *ROCK), z=320))
        parts.append(s3d.at(s3d.material(s3d.box("altar_slab", 840, 620, 120), *ROCK),
                            z=740, rx=-8))
        # square earth-rune inlay on the slab face
        parts.append(s3d.at(s3d.material(s3d.box("earth_rune", 220, 220, 24), *RUNE),
                            z=856, rx=-8))
        # four flanking standing stones
        for i, (sx, sy) in enumerate(((-560, -380), (560, -380), (-560, 380), (560, 380))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"standing_stone_{i}", 200, 620), *ROCK),
                                x=sx, y=sy, z=320))
    return s3d.assembly("rune_altar_earth_crag", *parts)
