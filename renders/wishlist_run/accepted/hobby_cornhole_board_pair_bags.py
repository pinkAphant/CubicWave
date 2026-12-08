"""Regulation tilted wooden cornhole toss board with four duck-cloth bean bags."""
import sand3d as s3d

BIRCH = ("birch", "#D9BA8C")
BLUE = ("painted_metal", "#2357A8")
RED = ("fabric", "#D42626")
BAG_BLUE = ("fabric", "#2A68C8")
STEEL = ("steel", "#343A40")

BOARD_W = 610
BOARD_D = 1220
BOARD_T = 22


def build():
    parts = []
    # Folding steel legs seated at z=0
    for side, lx in [("left", -240), ("right", 240)]:
        for end, ly in [("front", -480), ("rear", 480)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{side}_{end}", 28, 28, 220), *STEEL), x=lx, y=ly, z=0))

    # Tilted birch deck with 9-inch hole and painted stripes
    deck = s3d.at(s3d.material(s3d.box("birch_deck", BOARD_W, BOARD_D, BOARD_T), *BIRCH), z=180, rx=-10)
    hole = s3d.at(s3d.cylinder("hole_tool", 229, 80), y=-360, z=160)
    deck = s3d.cut(deck, hole)
    parts.append(deck)

    # Painted stripes on deck front/back
    for end, sy in [("front", -520), ("rear", 520)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"stripe_{end}", 560, 60, 10), *BLUE), y=sy, z=196, rx=-10))

    # 4 duck-cloth bean bags (2 red, 2 blue) resting on floor beside board
    with s3d.facets(8):
        for i, (bx, by, mat) in enumerate([
            (380, -220, RED),
            (440, -80, RED),
            (380, 80, BAG_BLUE),
            (440, 220, BAG_BLUE),
        ]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bean_bag_{i+1}", 110), *mat), x=bx, y=by, z=0))

    return s3d.assembly("hobby_cornhole_board_pair_bags", *parts)
