"""Vice City street tile: 6000 x 6000 crowned asphalt with a dashed centre lane.

The roadway runs along Y. A 57 mm slab carries a crown wedge that rises 40 mm
over a 2600 mm run (1.5 %) from each gutter to a 600 mm flat strip at 97 mm —
the classic road crown, kept inside the slab so the tile stays exactly 100 mm
tall. The white centre-lane paint (3 mm proud, tops at exactly 100 mm) sits on
that flat crown strip. Slab and crown join into one asphalt solid; four 800 mm
dashes with 500 mm gaps and 650 mm margins keep the tile seams paint-free.
"""
import sand3d as s3d

W, D, H = 6000, 6000, 100
DECK, CROWN = 57, 40            # gutter slab thickness, crown rise above it
FLAT = 600                      # flat crown strip the paint sits on
PAINT = 3                       # proud lane paint
DASH, GAP, MARGIN = 800, 500, 650   # 2*650 + 4*800 + 3*500 = 6000
ASPHALT = ("concrete", "#1f2124", 0.9)
LANE = ("plastic", "#f2f2ec", 0.55)


def build():
    deck = s3d.material(s3d.box("asphalt_deck", W, D, DECK), *ASPHALT)
    crown = s3d.material(s3d.at(s3d.wedge("crown", 5800, D, CROWN, FLAT), z=DECK), *ASPHALT)
    deck = s3d.join(deck, crown)
    dashes = []
    for i in range(4):
        dash = s3d.material(s3d.box(f"lane_dash_{i + 1}", 150, DASH, PAINT), *LANE)
        dashes.append(s3d.at(dash, x=0, y=-1950 + i * (DASH + GAP), z=DECK + CROWN))
    return s3d.group("road_straight", deck, *dashes)


PIECE_META = {"no_collider": [f"lane_dash_{i + 1}" for i in range(4)]}


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/R_Straight_6x6.glb")
