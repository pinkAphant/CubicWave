"""kit_spoon_soup — chunky brushed-steel soup spoon lying flat, faceted 12-gon bowl."""
import sand3d as s3d

STEEL = ("brushed_steel", "#CFD4DA")


def build():
    parts = []
    with s3d.facets(12):
        bowl = s3d.material(s3d.cylinder("spoon_bowl", 48, 18), *STEEL)
        bowl = s3d.at(bowl, x=0, y=-64, z=0)
        scoop = s3d.at(s3d.cylinder("scoop_cut", 34, 8), x=0, y=-64, z=10)
        bowl = s3d.cut(bowl, scoop)
        handle = s3d.at(s3d.material(s3d.box("spoon_handle", 18, 152, 12), *STEEL),
                        x=0, y=34, z=3)
        parts += [bowl, handle]
    return s3d.assembly("kit_spoon_soup", *parts)
