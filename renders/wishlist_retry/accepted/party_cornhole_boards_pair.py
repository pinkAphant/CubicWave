"""A pair of angled oak cornhole boards with four plump beanbags."""
import sand3d as s3d

OAK = ("oak", "#a47647")
RED = ("velvet", "#dc2626")
BLUE = ("velvet", "#2563eb")


def build():
    parts = []
    for side, cx in [("left", -305), ("right", 305)]:
        deck = s3d.at(s3d.material(s3d.box(f"cornhole_oak_deck_{side}", 610, 1220, 30), *OAK), x=cx, z=140, rx=12)
        cutter = s3d.at(s3d.cylinder(f"target_hole_cutter_{side}", 150, 100), x=cx, y=340, z=80)
        deck = s3d.cut(deck, cutter)
        parts.append(deck)
        for tag, x in [("inner", cx - 245), ("outer", cx + 245)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"cornhole_folding_leg_{side}_{tag}", 24, 24, 160), *OAK), x=x, y=430, z=0))
    with s3d.facets(8):
        for i, (x, y, mat) in enumerate([(-430, -430, RED), (-270, -430, RED), (270, -430, BLUE), (430, -430, BLUE)]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"plump_beanbag_{i}", 140), *mat), x=x, y=y, z=0))
    return s3d.assembly("party_cornhole_boards_pair", *parts)
