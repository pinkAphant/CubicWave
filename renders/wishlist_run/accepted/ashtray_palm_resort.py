"""Vice City turquoise ceramic palm-tree ashtray."""
import sand3d as s3d

WIDTH = 156
DEPTH = 156
HEIGHT = 112
CERAMIC = ("ceramic", "#38a8b8")
BARK = ("bark", "#6e4e34")
LEAF = ("leaf", "#3c8c48")


def build():
    with s3d.facets(12):
        dish = s3d.at(s3d.material(s3d.cylinder("palm_ashtray_dish", WIDTH, 24), *CERAMIC), z=0)
        cavity = s3d.at(s3d.cylinder("palm_ashtray_cavity", 124, 20), z=12)
        dish = s3d.cut(dish, cavity)
        trunk = s3d.at(s3d.material(s3d.cylinder("sculpted_palm_trunk", 24, 68), *BARK), z=20)
        crown = s3d.at(s3d.material(s3d.sphere("palm_leaf_canopy", 48), *LEAF), z=64)
    return s3d.assembly("ashtray_palm_resort", dish, trunk, crown)
