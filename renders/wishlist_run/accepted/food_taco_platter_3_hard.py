"""Stainless-steel U-wave taco holder cradling three loaded crunchy tacos."""
import sand3d as s3d

CHROME = ("chrome", "#D8DEE6")
OAK_SHELL = ("oak", "#E0B44C")
BEEF = ("oak", "#6E3820")
LETTUCE = ("leaf", "#42B848")
TOMATO = ("glossy_plastic", "#D42626")

WIDTH = 260
DEPTH = 140
HEIGHT = 85


def build():
    parts = []
    # Stainless-steel U-wave holder: 3 cradles + 4 vertical dividers
    with s3d.facets(8):
        for i, cx in enumerate((-84, 0, 84)):
            parts.append(s3d.at(s3d.material(s3d.box(f"holder_cradle_{i}", 72, DEPTH, 12), *CHROME), x=cx, z=0))
        for i, dx in enumerate((-122, -42, 42, 122)):
            parts.append(s3d.at(s3d.material(s3d.box(f"holder_divider_{i}", 12, DEPTH, 48), *CHROME), x=dx, z=12))

    # 3 loaded crunchy tacos
    for i, cx in enumerate((-84, 0, 84)):
        parts.append(s3d.at(s3d.material(s3d.box(f"taco_beef_{i}", 56, 104, 24), *BEEF), x=cx, z=12))
        parts.append(s3d.at(s3d.material(s3d.box(f"taco_shell_f_{i}", 64, 10, 62), *OAK_SHELL), x=cx, y=-48, z=12))
        parts.append(s3d.at(s3d.material(s3d.box(f"taco_shell_b_{i}", 64, 10, 62), *OAK_SHELL), x=cx, y=48, z=12))
        parts.append(s3d.at(s3d.material(s3d.box(f"taco_lettuce_{i}", 52, 96, 14), *LETTUCE), x=cx, z=36))
        parts.append(s3d.at(s3d.material(s3d.box(f"taco_tomato_{i}", 44, 24, 12), *TOMATO), x=cx, y=-16, z=50))

    return s3d.assembly("food_taco_platter_3_hard", *parts)
