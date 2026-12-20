import sand3d as s3d

WIDTH = 260
DEPTH = 260
HEIGHT = 58
DISH_H = 42
CAVITY_D = 224
CAVITY_DEPTH = 32
FILLING_H = 12
NUT_H = 6

CERAMIC = ("ceramic", "#faf7f2")
FILLING = ("oak", "#7a421d")
PECAN = ("oak", "#5c3a21")


def build():
    with s3d.facets(8):
        dish = s3d.cylinder("scalloped_ceramic_dish", WIDTH, DISH_H)
        dish = s3d.shell(dish, 18, open="+Z")
        dish = s3d.at(dish, z=0)
        s3d.material(dish, *CERAMIC)
        filling = s3d.cylinder("caramelized_pie_filling", CAVITY_D, FILLING_H)
        filling = s3d.at(filling, z=DISH_H - CAVITY_DEPTH)
        s3d.material(filling, *FILLING)
        parts = [dish, filling]
        for i in range(8):
            import math
            a = math.radians(i * 45)
            r = 65
            nut = s3d.sphere(f"pecan_half_{i}", 22)
            nut = s3d.at(nut, x=r * math.cos(a), y=r * math.sin(a), z=DISH_H - CAVITY_DEPTH + FILLING_H)
            s3d.material(nut, *PECAN)
            parts.append(nut)
    return s3d.assembly("thx_pecan_pie_ceramic_dish", *parts)
