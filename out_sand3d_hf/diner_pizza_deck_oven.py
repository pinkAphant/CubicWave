"""Twin-deck stacked commercial stainless pizza oven (1420x1020x1480 mm).

4-leg dark stand, two stacked insulated hearth ovens each with a warm ceramic
baking deck and drop-down steel door with oak cool-touch handle
(pizza_door_top / pizza_door_bot), front thermostat dial panels.
"""
import sand3d as s3d

STEEL = ("brushed_steel", "#C0C8CE")
DARK = ("painted_metal", "#34383E")
CERAMIC = ("ceramic", "#C6A47E")
OAK = ("oak", "#B6844E")
RED = ("painted_metal", "#C8282A")


def build():
    parts = []
    n = 0
    for x in (-640, 640):
        for y in (-440, 440):
            parts.append(s3d.at(s3d.material(s3d.box("stand_leg_%d" % n, 90, 90, 580), *DARK), x=x, y=y, z=0))
            n += 1
    parts.append(s3d.at(s3d.material(s3d.box("stand_shelf", 1200, 840, 40), *DARK), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("stand_frame", 1240, 900, 56), *DARK), z=516))

    for base_z, tag in ((580, "bot"), (1020, "top")):
        body = s3d.at(s3d.material(s3d.box("oven_body_" + tag, 1420, 1020, 440), *STEEL), z=base_z)
        body = s3d.cut(body, s3d.at(s3d.box("oven_mouth", 1000, 140, 240), y=-450, z=base_z + 100))
        body = s3d.cut(body, s3d.at(s3d.box("oven_chamber", 1100, 900, 300), y=-70, z=base_z + 120))
        parts.append(body)

        parts.append(s3d.at(s3d.material(s3d.box("hearth_deck", 980, 340, 34), *CERAMIC), y=-330, z=base_z + 68))

        slab = s3d.at(s3d.material(s3d.box("pizza_door_" + tag, 1000, 70, 240), *STEEL), y=-474, z=base_z + 100)
        s3d.joint("pizza_door_" + tag, slab, on=s3d.bbox(body, "-Y-Z"), kind="revolute", axis="X", range=(0, 90))
        parts.append(slab)
        parts.append(s3d.at(s3d.material(s3d.cylinder("oak_handle_" + tag, 40, 700), *OAK), ry=90, x=-350, y=-490, z=base_z + 280))

        parts.append(s3d.at(s3d.material(s3d.box("thermo_box_" + tag, 60, 20, 120), *STEEL), x=600, y=-500, z=base_z + 150))
        if tag == "top":
            parts.append(s3d.at(s3d.material(s3d.box("oven_top_cap", 1420, 1020, 20), *STEEL), z=1460))
        parts.append(s3d.at(s3d.material(s3d.cylinder("thermo_dial_" + tag, 80, 30), *RED), x=600, y=-478, z=base_z + 170, rx=90))

    return s3d.assembly("diner_pizza_deck_oven", *parts)
