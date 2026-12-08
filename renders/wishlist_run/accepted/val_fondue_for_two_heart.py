"""Heart-shaped ceramic chocolate fondue mug with two dipping forks."""
import sand3d as s3d

WIDTH = 180
DEPTH = 165
HEIGHT = 155

HEART = [
    (0, -82),
    (-62, -22),
    (-90, 28),
    (-78, 66),
    (-52, 82),
    (-25, 72),
    (0, 42),
    (25, 72),
    (52, 82),
    (78, 66),
    (90, 28),
    (62, -22),
]

CERAMIC = ("ceramic", "#dc2626")
CHOCOLATE = ("oak", "#3f2718")
STEEL = ("brushed_steel", "#c2c8ce")


def build():
    parts = []
    with s3d.facets(8):
        heart = s3d.at(s3d.extrude("heart_bowl_stand", s3d.poly(HEART), 42), z=0)
        cavity = s3d.at(s3d.extrude("heart_bowl_cavity", s3d.poly(HEART), 28), z=14)
        parts.append(s3d.material(s3d.cut(heart, cavity), *CERAMIC))

        chocolate = s3d.at(s3d.extrude("melted_chocolate", s3d.poly(HEART), 18), z=14)
        parts.append(s3d.material(chocolate, *CHOCOLATE))

        for side, x in (("left", -28), ("right", 28)):
            shaft = s3d.at(s3d.box(f"{side}_dipping_fork_shaft", 10, 10, 125), x=x, y=0, z=30)
            tine_l = s3d.at(s3d.box(f"{side}_fork_tine_inner", 8, 10, 28), x=x - 10, y=0, z=127)
            tine_r = s3d.at(s3d.box(f"{side}_fork_tine_outer", 8, 10, 28), x=x + 10, y=0, z=127)
            parts.extend([
                s3d.material(shaft, *STEEL),
                s3d.material(tine_l, *STEEL),
                s3d.material(tine_r, *STEEL),
            ])

    return s3d.assembly("val_fondue_for_two_heart", *parts)
