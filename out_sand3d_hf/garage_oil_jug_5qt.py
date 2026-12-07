"""Lootable 5-quart ribbed motor oil jug with cut-through side grip handle."""
import sand3d as s3d

GOLD = ("glossy_plastic", "#E6B422")
RED = ("glossy_plastic", "#C82824")
BLACK = ("plastic", "#22252A")

WIDTH = 220
DEPTH = 112
HEIGHT = 310


def build():
    parts = []
    # Main jug body (220 x 112 x 260) with cut-through side grip handle
    jug_outer = s3d.at(
        s3d.material(s3d.box("oil_jug_body", WIDTH, DEPTH, 260), *GOLD),
        z=0,
    )
    handle_hole = s3d.at(
        s3d.box("jug_handle_hole", 44, DEPTH + 20, 120),
        x=-58,
        z=96,
    )
    jug = s3d.cut(jug_outer, handle_hole)
    parts.append(jug)

    # Embossed front label plaque in black-and-red plastic (stepped +4 mm on -Y)
    label_black = s3d.at(
        s3d.material(s3d.box("jug_label_black", 110, 10, 140), *BLACK),
        x=26,
        y=-55,
        z=64,
    )
    label_red = s3d.at(
        s3d.material(s3d.box("jug_label_red", 86, 10, 44), *RED),
        x=26,
        y=-59,
        z=136,
    )
    parts.extend([label_black, label_red])

    # Offset neck and ribbed red screw cap reaching z=310
    with s3d.facets(10):
        neck = s3d.at(
            s3d.material(s3d.cylinder("jug_neck", 54, 24), *GOLD),
            x=48,
            z=260,
        )
        cap = s3d.at(
            s3d.material(s3d.cylinder("jug_screw_cap", 62, 26), *RED),
            x=48,
            z=284,
        )
        parts.extend([neck, cap])

    return s3d.assembly("garage_oil_jug_5qt", *parts)
