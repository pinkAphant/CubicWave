"""Musical snow globe with golden open stable, manger, and star."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
GLASS = ("glass", "#E6F4F8")
BRASS = ("brass", "#D4A843")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("carved_windup_base", 135, 38), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_upper_collar", 112, 14), *OAK), z=38))
        parts.append(s3d.at(s3d.material(s3d.sphere("glass_snow_dome", 110), *GLASS), z=52))
        for x in (-30, 30):
            parts.append(s3d.at(s3d.material(s3d.box("stable_pier", 12, 12, 48), *BRASS), x=x, z=52))
        parts.append(s3d.at(s3d.material(s3d.wedge("stable_roof", 78, 28, 24), *BRASS), z=100))
        parts.append(s3d.at(s3d.material(s3d.box("golden_manger", 38, 24, 16), *BRASS), z=52))
        parts.append(s3d.at(s3d.material(s3d.box("star_support", 10, 10, 41), *BRASS), z=124))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nativity_star", 22, 10), *BRASS), z=165))
        parts.append(s3d.at(s3d.material(s3d.box("windup_key", 12, 12, 12), *BRASS), y=60, z=15))
    return s3d.assembly("xmas_snow_globe_nativity", *parts)
