"""Coastal blunt-faceted harbor seagull standing boldly at z=0 (180x420x340mm)."""
import sand3d as s3d

WHITE = ("ceramic", "#F2F2EE")
SLATE = ("fabric", "#6E7884")
BLACK = ("velvet", "#26282C")
ORANGE = ("plastic", "#E07820")
YELLOW = ("glossy_plastic", "#F0C030")
RED = ("glossy_plastic", "#C02820")
EYE = ("glossy_plastic", "#181818")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.wedge(f"webbed_foot_{sx}", 46, 62, 12), *ORANGE), x=sx * 40, y=8, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}", 18, 135), *ORANGE), x=sx * 40, y=0, z=4))
            parts.append(s3d.at(s3d.material(s3d.box(f"wing_{sx}", 16, 350, 56), *SLATE), x=sx * 82, y=-77, z=200))
            parts.append(s3d.at(s3d.material(s3d.wedge(f"black_flight_{sx}", 16, 30, 94), *BLACK), x=sx * 82, y=-158, z=200, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"eye_{sx}", 12, 12), *EYE), x=(30 if sx>0 else -50), y=88, z=315, ry=90))
        body = s3d.at(s3d.material(s3d.cylinder("white_breast", 170, 200), *WHITE), y=50, z=190, rx=80)
        tail = s3d.at(s3d.material(s3d.box("white_tail", 74, 120, 12), *WHITE), y=-185, z=210, rx=3)
        head = s3d.at(s3d.material(s3d.box("boxy_head", 78, 82, 125), *WHITE), y=95, z=215)
        beak = s3d.at(s3d.material(s3d.cone("yellow_beak", 24, 70), *YELLOW), y=98, z=310, rx=-90)
        parts.append(s3d.at(s3d.material(s3d.box("red_beak_dot", 10, 10, 10), *RED), y=163, z=300))
    parts += [body, tail, head, beak]
    return s3d.assembly("wild_seagull_standing", *parts)
