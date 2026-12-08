import sand3d as s3d

WIDTH = 240
DEPTH = 210
HEIGHT = 85
BOX = ("fabric", "#faf7f2")
DOUGH = ("oak", "#d9a05b")
PINK = ("ceramic", "#ec4899")
CHOC = ("oak", "#4a2c1a")


def build():
    parts = [s3d.at(s3d.material(s3d.box("bakery_box_base", 240, 210, 10), *BOX), z=0)]
    for name, x, y, w, d in [("left", -115, 0, 10, 210), ("right", 115, 0, 10, 210), ("back", 0, 100, 220, 10)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"box_{name}_wall", w, d, 75), *BOX), x=x, y=y, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("window_front_sill", 220, 10, 20), *BOX), y=-100, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("window_front_lintel", 220, 10, 15), *BOX), y=-100, z=70))
    heart = [(0, -36), (-31, -9), (-40, 16), (-30, 34), (-14, 36), (0, 22), (14, 36), (30, 34), (40, 16), (31, -9)]
    for i, (x, y) in enumerate([(-55, -45), (55, -45), (-55, 45), (55, 45)]):
        dough = s3d.extrude(f"heart_donut_{i}", s3d.poly(heart), 18)
        parts.append(s3d.at(s3d.material(dough, *DOUGH), x=x, y=y, z=10))
        glaze = s3d.extrude(f"heart_glaze_{i}", s3d.poly([(a * 0.96, b * 0.96) for a, b in heart]), 10)
        parts.append(s3d.at(s3d.material(glaze, *(PINK if i % 2 == 0 else CHOC)), x=x, y=y, z=28))
    return s3d.assembly("val_donut_heart_bouquet_box", *parts)
