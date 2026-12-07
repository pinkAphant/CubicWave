"""Knocked-over corrugated steel trash can spilling alley rubbish (1080x620x510 mm).

Hollow fluted galvanized can lying on its side with open mouth facing +X, a detached
dented lid leaning tilted against the rim, and a lumpy spilled scatter of crumpled
plastic bags, two dented aluminium cans, and a crushed cardboard box. Dynamic prop.
"""
import sand3d as s3d

PIECE_META = {
    "dynamic_root": True,
    "mass_kg": {"corrugated_tub": 8.0},
}

GALV = ("brushed_steel", "#A8AEB4")
BAG_GREY = ("plastic", "#C9C9C0")
BAG_BLUE = ("plastic", "#4A6FA5")
BAG_BLACK = ("plastic", "#2E3236")
CAN_RED = ("glossy_plastic", "#C03A2B")
CAN_BLUE = ("glossy_plastic", "#2B5FC0")
CARDBOARD = ("birch", "#B08D57")


def _ground_flat(solid):
    return s3d.cut(solid, s3d.at(s3d.box("ground_cut", 2400, 2400, 100), z=-100))


def build():
    with s3d.facets(10):
        tub = s3d.loft("corrugated_tub",
                       s3d.at(s3d.polygon(10, 504), z=0),
                       s3d.at(s3d.polygon(10, 504), z=680))
        tub = s3d.cut(tub, s3d.loft("tub_void",
                                    s3d.at(s3d.polygon(10, 446), z=18),
                                    s3d.at(s3d.polygon(10, 446), z=690)))
    tub = s3d.material(tub, *GALV)

    import math as _m
    tub = s3d.at(tub, x=-480, z=250, ry=90)
    parts = [tub]
    for idx, a in enumerate((25, 48, 132, 155)):
        rib = s3d.box(f"corrugation_rib_{idx}", 636, 16, 16)
        parts.append(s3d.at(s3d.material(rib, *GALV), x=-140,
                            y=round(234 * _m.cos(_m.radians(a))),
                            z=round(250 + 234 * _m.sin(_m.radians(a)))))
    with s3d.facets(8):
        lid = s3d.join(s3d.cylinder("lid_disc", 520, 24),
                       s3d.at(s3d.dome("lid_dome", 440, 42), z=24))
        lid = s3d.cut(lid, s3d.at(s3d.sphere("dent", 160), x=180, y=120, z=30))
    lid = s3d.material(lid, *GALV)
    lid = s3d.at(lid, x=260, y=40, z=245, ry=76)

    with s3d.facets(6):
        bag1 = s3d.dome("crumpled_bag_1", 170, 95)
        bag2 = s3d.dome("crumpled_bag_2", 120, 80)
        bag3 = s3d.dome("crumpled_bag_3", 100, 70)
        bag4 = s3d.dome("crumpled_bag_4", 150, 70)
    bag1 = s3d.at(s3d.material(bag1, *BAG_GREY), x=250, y=-60, z=0)
    bag2 = s3d.at(s3d.material(bag2, *BAG_BLUE), x=391, y=-30, z=0)
    bag3 = s3d.at(s3d.material(bag3, *BAG_BLACK), x=497, y=-30, z=0)
    bag4 = s3d.at(s3d.material(bag4, *BAG_GREY), x=520, y=315, z=30)

    with s3d.facets(6):
        can1 = s3d.cylinder("dented_can_1", 66, 120)
        can2 = s3d.cylinder("dented_can_2", 66, 120)
        dent1 = s3d.sphere("can_dent_1", 60)
        dent2 = s3d.sphere("can_dent_2", 60)
    can1 = s3d.cut(can1, s3d.at(dent1, x=30, z=60))
    can1 = s3d.at(s3d.material(can1, *CAN_RED), x=556, y=120, z=33, rx=90, rz=5)
    can2 = s3d.cut(can2, s3d.at(dent2, x=-30, z=50))
    can2 = s3d.at(s3d.material(can2, *CAN_BLUE), x=217, y=140, z=21, rx=90)
    can2 = _ground_flat(can2)

    box = s3d.chamfer(s3d.box("crushed_box", 210, 160, 70), 10)
    box = s3d.at(s3d.material(box, *CARDBOARD), x=454, y=138, z=7, rz=35)

    return s3d.assembly("trash_can_corrugated_tipped",
                        *parts, lid, bag1, bag2, bag3, can1, can2, box, bag4)
