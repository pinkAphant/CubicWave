"""Vice City crossing tile: 6000 x 6000 flat asphalt deck with white zebra bars.

Six continental zebra bars — 500 mm wide with 500 mm gaps and 250 mm margins —
run 2400 mm long along Y, the traffic direction, spanning the crossing across
X. The deck tops at 97 mm so the 3 mm paint reaches exactly the 100 mm tile
height. Crossings sit where the crown flattens, so the deck is flat.
"""
import sand3d as s3d

W, D, H = 6000, 6000, 100
DECK, PAINT = 97, 3
BAR_W, BAR_L, BAR_PITCH = 500, 2400, 1000   # 6 bars: 250 + 6*500 + 5*500 + 250 = 6000
ASPHALT = ("concrete", "#1f2124", 0.9)
ZEBRA = ("plastic", "#f2f2ec", 0.55)


def build():
    deck = s3d.material(s3d.box("asphalt_deck", W, D, DECK), *ASPHALT)
    bars = []
    for i in range(6):
        bar = s3d.material(s3d.box(f"zebra_{i + 1}", BAR_W, BAR_L, PAINT), *ZEBRA)
        bars.append(s3d.at(bar, x=-2500 + i * BAR_PITCH, y=0, z=DECK))
    return s3d.group("road_crosswalk", deck, *bars)


PIECE_META = {"no_collider": [f"zebra_{i + 1}" for i in range(6)]}


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/R_Crosswalk_6x6.glb")
