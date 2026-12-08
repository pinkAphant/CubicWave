"""Glazed white ceramic ring dish with brass rim and twin cat-ear pegs."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4F2EE")
BRASS = ("brass", "#D6B04A")


def build():
    with s3d.facets(24):
        dish_outer = s3d.at(s3d.cylinder("cat_ear_dish_outer", 112, 24), z=0)
        dish_cavity = s3d.at(s3d.cylinder("cat_ear_dish_cavity", 92, 20), z=10)
        dish = s3d.at(s3d.material(s3d.cut(dish_outer, dish_cavity), *CERAMIC), z=0)

    with s3d.facets(8):
        rim_outer = s3d.at(s3d.cylinder("cat_ear_brass_rim_outer", 112, 10), z=24)
        rim_inner = s3d.at(s3d.cylinder("cat_ear_brass_rim_inner", 92, 10), z=24)
        rim = s3d.material(s3d.cut(rim_outer, rim_inner), *BRASS)

    ears = []
    for side, x in (("left", -28), ("right", 28)):
        ear = s3d.at(
            s3d.material(s3d.wedge(f"cat_ear_peg_{side}", 24, 24, 30), *CERAMIC),
            x=x,
            y=0,
            z=24,
        )
        ears.append(ear)

    return s3d.assembly("ring_dish_cat_ear", dish, rim, *ears)
