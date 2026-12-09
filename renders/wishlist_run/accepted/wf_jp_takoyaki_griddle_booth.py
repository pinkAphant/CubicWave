"""Japanese festival takoyaki street stall with cast-iron griddle and red awning (1500x850x2150 mm)."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
STEEL = ("steel", "#2A2E33")
FABRIC = ("fabric", "#D62424")
CREAM = ("ceramic", "#F4EAD8")


def build():
    parts = []
    # Four corner timber posts
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        parts.append(s3d.at(s3d.material(s3d.box("stall_post_%d" % i, 64, 64, 2020), *OAK), x=sx * 710, y=sy * 385, z=0))
    # Front counter with recessed griddle well
    counter = s3d.at(s3d.material(s3d.box("oak_counter", 1500, 850, 80), *OAK), z=880)
    counter = s3d.cut(counter, s3d.at(s3d.box("griddle_well", 620, 420, 60), x=-280, z=900))
    parts.append(counter)
    parts.append(s3d.at(s3d.material(s3d.box("counter_skirt", 1420, 770, 880), *OAK), z=0))
    # Dimpled cast-iron takoyaki griddle plate
    parts.append(s3d.at(s3d.material(s3d.box("griddle_plate", 600, 400, 36), *STEEL), x=-280, z=900))
    with s3d.facets(8):
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.sphere("takoyaki_ball_%d" % i, 56), *CREAM), x=-480 + (i % 3) * 180, y=-80 + (i // 3) * 160, z=936))
    # Red fabric awning roof
    parts.append(s3d.at(s3d.material(s3d.box("awning_roof", 1500, 850, 40), *FABRIC), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("awning_valance", 1500, 24, 90), *FABRIC), y=-413, z=1940))
    return s3d.assembly("wf_jp_takoyaki_griddle_booth", *parts)
