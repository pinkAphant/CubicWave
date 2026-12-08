"""Solar Temple Sundial Pillar 1050x1050x1650 mm seated at z=0: fluted marble column on square plinth, horizontal brass hour-ring dial plate, and angled gnomon fin (s3d.facets(12))."""
import sand3d as s3d

MARBLE = ("marble", "#DED8C8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.box("plinth_1", 1050, 1050, 160), *MARBLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("plinth_2", 820, 820, 120), *MARBLE), z=160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("column", 520, 1000), *MARBLE), z=280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capital", 640, 120), *MARBLE), z=1280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dial_plate", 760, 60), *BRASS), z=1400))
        parts.append(s3d.at(s3d.material(s3d.wedge("gnomon", 60, 300, 190), *BRASS), z=1460))
    return s3d.assembly("rpg_obelisk_sun_sundial", *parts)
