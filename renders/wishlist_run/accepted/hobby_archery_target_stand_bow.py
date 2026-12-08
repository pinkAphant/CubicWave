"""Straw/foam archery target on wooden tripod easel with leaning recurve bow and quiver."""
import sand3d as s3d

FOAM = ("foam", "#F2F2EE")
BLACK = ("foam", "#1E2024")
CYAN = ("foam", "#42B8FF")
RED = ("foam", "#D42626")
YELLOW = ("foam", "#FFCA3A")
PINE = ("pine", "#B58352")
OAK = ("oak", "#6E3820")
LEATHER = ("leather", "#5A3620")


def build():
    parts = []
    # Wooden tripod easel seated at z=0
    for sx in (-1, 1):
        leg_f = s3d.at(s3d.box(f"easel_leg_f_{sx}", 44, 44, 1080), x=sx * 260, y=-180, z=0, rx=-12)
        leg_b = s3d.at(s3d.box(f"easel_leg_b_{sx}", 44, 44, 1080), x=sx * 260, y=180, z=0, rx=12)
        parts.extend([s3d.material(leg_f, *PINE), s3d.material(leg_b, *PINE)])
    crossbar = s3d.at(s3d.box("easel_crossbar", 620, 48, 48), y=0, z=420)
    parts.append(s3d.material(crossbar, *PINE))

    # Concentric archery target face (d=560, y=+20..+120)
    with s3d.facets(12):
        r_outer = s3d.at(s3d.cylinder("target_outer", 560, 100), y=20, z=740, rx=90)
        r_black = s3d.at(s3d.cylinder("target_black", 420, 12), y=-76, z=740, rx=90)
        r_cyan = s3d.at(s3d.cylinder("target_cyan", 280, 12), y=-84, z=740, rx=90)
        r_red = s3d.at(s3d.cylinder("target_red", 160, 12), y=-92, z=740, rx=90)
        r_gold = s3d.at(s3d.cylinder("target_gold", 64, 12), y=-100, z=740, rx=90)
        parts.extend([
            s3d.material(r_outer, *FOAM),
            s3d.material(r_black, *BLACK),
            s3d.material(r_cyan, *CYAN),
            s3d.material(r_red, *RED),
            s3d.material(r_gold, *YELLOW),
        ])

    # Leaning recurve bow + quiver on the right side (x=+320)
    bow_stick = s3d.at(s3d.box("recurve_bow", 32, 32, 1180), x=320, y=-120, z=20, rx=8)
    parts.append(s3d.material(bow_stick, *OAK))
    with s3d.facets(8):
        quiver = s3d.at(s3d.cylinder("arrow_quiver", 110, 380), x=320, y=120, z=0)
        parts.append(s3d.material(quiver, *LEATHER))

    return s3d.assembly("hobby_archery_target_stand_bow", *parts)
