"""Desert Pharaoh Obelisk 980x680x2150 mm seated at z=0."""
import sand3d as s3d

SAND = ("sand", "#D8C298")
ROCK = ("rock", "#C8A46E")
BRASS = ("brass", "#E8BE48")


def build():
    parts = []
    # Base drift plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("obelisk_plinth", 980, 680, 220), *SAND), z=0)
    parts.append(plinth)

    with s3d.facets(8):
        # Tapered sandstone shaft (z=220..1820)
        shaft = s3d.at(s3d.material(s3d.cone("obelisk_shaft", 420, 1600, d2=240), *ROCK), z=220)
        # Gilded pyramidion tip (z=1820..2150)
        tip = s3d.at(s3d.material(s3d.cone("obelisk_pyramidion", 260, 330, d2=0), *BRASS), z=1820)
        parts.extend([shaft, tip])

    return s3d.assembly("rpg_obelisk_desert_stele", *parts)
