"""Compact 2-seat fabric loveseat-scale sofa 1560x840x840mm.

Front at -Y, floor z=0. Four tapered oak feet, chamfered base deck
(z=120..260), twin square track arms (z=116..596), sloped backrest
(z=220..840), two chamfered seat cushions (seat top z=416) and two plush
back cushions. Rounded edges via s3d.facets(8).
"""
import sand3d as s3d

FABRIC = ("fabric", "#4F6373")
FABRIC_LT = ("fabric", "#5A7082")
OAK = ("oak", "#8B5E3C")


def build():
    parts = []
    # four tapered oak feet 45x45x120
    for i, (fx, fy) in enumerate(((-700, -340), (700, -340),
                                  (-700, 340), (700, 340))):
        with s3d.facets(8):
            parts.append(s3d.material(
                s3d.at(s3d.box("tapered_foot_%d" % i, 45, 45, 120),
                       x=fx, y=fy, z=0), *OAK))
    # chamfered base deck 1520x800x140 at z=120..260
    with s3d.facets(8):
        parts.append(s3d.material(
            s3d.chamfer(
                s3d.at(s3d.box("base_deck", 1520, 800, 140), z=120), 20),
            *FABRIC))
    # twin square track arms 150x840x480 at z=116..596 (front/back +/-420)
    for i, sx in enumerate((-705, 705)):
        parts.append(s3d.material(
            s3d.at(s3d.box("track_arm_%d" % i, 150, 840, 480), x=sx, z=116),
            *FABRIC))
    # sloped backrest 1260x160x620 at z=220..840, y 256..416
    back = s3d.wedge("backrest", 1260, 160, 620, top=90)
    back = s3d.at(back, y=336, z=220)
    back = s3d.material(back, *FABRIC)
    parts.append(back)
    # two removable-look chamfered seat cushions 620x640x160 (top z=416)
    for i, sx in enumerate((-310, 310)):
        with s3d.facets(8):
            parts.append(s3d.material(
                s3d.chamfer(
                    s3d.at(s3d.box("seat_cushion_%d" % i, 620, 640, 160),
                           x=sx, y=-60, z=256), 25),
                *FABRIC_LT))
    # two plush back cushions 620x150x400 (embed into seat top and backrest)
    for i, sx in enumerate((-310, 310)):
        with s3d.facets(8):
            parts.append(s3d.material(
                s3d.chamfer(
                    s3d.at(s3d.box("back_cushion_%d" % i, 620, 150, 400),
                           x=sx, y=185, z=412), 25),
                *FABRIC_LT))
    return s3d.assembly("sofa_2seat_fabric", *parts)
