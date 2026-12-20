import sand3d as s3d

WIDTH = 112
DEPTH = 112
HEIGHT = 54
WHITE = ("ceramic", "#F4F2EE")
GOLD = ("brass", "#D6B04A")


def build():
    with s3d.facets(8):
        dish = s3d.at(s3d.material(s3d.cylinder("cat_ear_ring_dish", 112, 24), *WHITE), z=0)
        s3d.chamfer(dish, 4, edges="top")
        rim = s3d.at(s3d.material(s3d.torus("brass_rim", 104, 8), *GOLD), z=20)
        ears = []
        for side, x in (("left", -34), ("right", 34)):
            ear = s3d.at(s3d.material(s3d.cone(f"sculpted_cat_ear_{side}", 22, 30, d2=2), *WHITE), x=x, y=24, z=24)
            ears.append(ear)
    return s3d.assembly("ring_dish_cat_ear", dish, rim, *ears)
