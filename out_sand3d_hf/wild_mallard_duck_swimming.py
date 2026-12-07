"""Floating blunt-faceted mallard drake resting flat on water level z=0 (220x480x260 mm).

Boat-shaped flat-bottomed 8-facet body with grey-tan flanks, deep chestnut chest,
dark curled tail tip, crisp white neck ring, glossy emerald blocky head, and a wide
flat bright-yellow duck bill extending +Y.
"""
import sand3d as s3d

FLANK = ("fabric", "#9A8F7A")
CHEST = ("leather", "#6B3A26")
DARK = ("leather", "#2A2C30")
WHITE = ("ceramic", "#F2F2EC")
GREEN = ("leaf", "#1E6B3C")
BILL = ("plastic", "#E8C22E")
EYE = ("glossy_plastic", "#101012")


def build():
    with s3d.facets(8):
        body = s3d.loft("duck_body",
                        s3d.at(s3d.ellipse(150, 380), y=-10, z=0),
                        s3d.at(s3d.ellipse(220, 430), y=-10, z=60),
                        s3d.at(s3d.ellipse(150, 340), y=-20, z=120),
                        s3d.at(s3d.ellipse(90, 220), y=-40, z=150))
    body = s3d.material(body, *FLANK)

    with s3d.facets(8):
        chest = s3d.loft("chestnut_chest",
                         s3d.at(s3d.ellipse(168, 190), y=110, z=20),
                         s3d.at(s3d.ellipse(178, 200), y=110, z=70),
                         s3d.at(s3d.ellipse(120, 130), y=115, z=130))
    chest = s3d.material(chest, *CHEST)

    tail = s3d.at(s3d.material(s3d.wedge("curled_tail", 60, 70, 52), *DARK),
                  y=-207, z=118, rx=-22)

    with s3d.facets(8):
        ring = s3d.at(s3d.material(s3d.cylinder("neck_ring", 88, 22), *WHITE),
                      y=118, z=142)
        neck = s3d.at(s3d.material(s3d.cylinder("neck", 62, 50), *GREEN),
                      y=122, z=162)
        head = s3d.at(s3d.material(s3d.sphere("drake_head", 84), *GREEN),
                      y=128, z=176)

    bill = s3d.chamfer(s3d.box("duck_bill", 56, 82, 14), 5)
    bill = s3d.at(s3d.material(bill, *BILL), y=200, z=196)

    eye_l = s3d.at(s3d.material(s3d.box("eye", 14, 14, 14), *EYE), x=-36, y=148, z=224)
    eye_r = s3d.at(s3d.material(s3d.box("eye", 14, 14, 14), *EYE), x=36, y=148, z=224)

    return s3d.assembly("wild_mallard_duck_swimming",
                        body, chest, tail, ring, neck, head, bill, eye_l, eye_r)
