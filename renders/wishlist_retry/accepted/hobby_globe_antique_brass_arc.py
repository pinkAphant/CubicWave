"""Antique desktop world globe on turned mahogany base and brass meridian arc (240x240x360 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
BRASS = ("brass", "#D9AC3C")
OCEAN = ("ceramic", "#D9C8A8")
LAND = ("leaf", "#5C8A4E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("turned_base", 180, 36), *WALNUT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_collar", 120, 24), *WALNUT), z=36))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_stem", 44, 110), *WALNUT), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("globe_socket", 90, 24), *BRASS), z=170))
        parts.append(s3d.at(s3d.material(s3d.sphere("ocean_sphere", 200), *OCEAN), z=160))
        parts.append(s3d.at(s3d.material(s3d.sphere("continent_americas", 76), *LAND), x=-48, y=-68, z=240))
        parts.append(s3d.at(s3d.material(s3d.sphere("continent_eurasia", 84), *LAND), x=52, y=-52, z=250))
        parts.append(s3d.at(s3d.material(s3d.sphere("continent_africa", 64), *LAND), x=20, y=-88, z=200))
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.torus("meridian_arc", 224, 16), *BRASS), z=180, rx=90))
    return s3d.assembly("hobby_globe_antique_brass_arc", *parts)
