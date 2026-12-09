"""Oval hammered brass bar tip dish seated at z=0 holding coins and a folded bill."""
import sand3d as s3d

BRASS = ("brass", "#c9a24b")
CHROME = ("chrome", "#c0c8d0")
BILL = ("fabric", "#4a7c59")


def build():
    with s3d.facets(12):
        dish_outer = s3d.at(s3d.cylinder("tip_dish_outer", 156, 24), z=0)
        dish_cut = s3d.at(s3d.cylinder("tip_dish_cut", 136, 20), z=6)
        dish = s3d.material(s3d.cut(dish_outer, dish_cut), *BRASS)

    with s3d.facets(8):
        coins = []
        for i, (cx, cy) in enumerate(((-28, -18), (26, -20), (0, 22))):
            coins.append(s3d.at(s3d.material(s3d.cylinder(f"tip_coin_{i}", 26, 10), *CHROME), x=cx, y=cy, z=6))
        bill = s3d.at(s3d.material(s3d.box("folded_bill", 60, 34, 10), *BILL), x=10, y=14, z=6)

    return s3d.assembly("bar_tip_tray_brass", dish, *coins, bill)
