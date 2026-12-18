"""Stainless U-wave taco holder cradling three loaded crunchy tacos (260x140x85mm)."""
import sand3d as s3d

CHROME = ("chrome", "#D8DEE6")
SHELL = ("oak", "#E0B44C")
BEEF = ("oak", "#6E3820")
LETTUCE = ("leaf", "#42B848")
TOMATO = ("painted_metal", "#D6342C")


def build():
    parts = []
    # Chrome zigzag U-wave stand (260 x 140 x 24)
    parts.append(s3d.at(s3d.material(s3d.box("holder_base", 260, 140, 12), *CHROME), z=0))
    for i, rx in enumerate((-84, 0, 84)):
        parts.append(s3d.at(s3d.material(s3d.box(f"holder_rib_{i}", 12, 132, 16), *CHROME), x=rx, z=12))

    # 3 loaded crunchy tacos
    with s3d.facets(8):
        for i, tx in enumerate((-84, 0, 84)):
            parts.append(s3d.at(s3d.material(s3d.tube(f"taco_shell_{i}", 76, 58, 64), *SHELL), x=tx, z=28))
            parts.append(s3d.at(s3d.material(s3d.box(f"beef_{i}", 54, 34, 22), *BEEF), x=tx, z=48))
            parts.append(s3d.at(s3d.material(s3d.box(f"lettuce_{i}", 56, 28, 12), *LETTUCE), x=tx, y=-14, z=62))
            parts.append(s3d.at(s3d.material(s3d.box(f"tomato_{i}", 22, 20, 12), *TOMATO), x=tx + 10, y=12, z=66))

    return s3d.assembly("food_taco_platter_3_hard", *parts)
