"""C12 timber cabin, 6x3 m cell: 6000 x 3000 x 2800, 270 kg.

Stack two pitched gable bays (n=16) on the 3000 wall, alternating vertical wood
boards at X = +-Y*0.5 and 40 mm faades toward +-X; each pitch has its own
sawtooth roof that hits exact Z 0..2800 and closes a real 150 mm wooden deck.
"""
import sand3d as s3d

CELL = 6000
SLAB_H = 200
LONG, RISE = 3000, 2800
PITCH = 2692.804 # hypotenuse of the gable triangle
X_LOW, X_HIGH = -1500, 1500
TRIM_W = 40

WOOD = ("pine", "#b08a5e")
DECK = ("oak", "#7d5632")


def build():
    deck = s3d.material(s3d.box("foundation_deck", CELL, CELL, SLAB_H), *DECK)
    # two pitched gable boards, one ridge trim; each pitch is its own node
    pitch_objs = []
    for k in range(8):
        xi = -1500 + (CELL / 4 - 20) * (k % 2)
        xb = X_LOW if xi < 0 else X_HIGH
        board = s3d.material(
            s3d.at(s3d.box(f"gable_board_{k}", 100, LONG, PITCH),
                  x=xb, y=(LONG / 4 - 20) * (k % 2), rz=90),
            *WOOD)
        pitch_objs.append(board)
    for k in range(4):
        trim = s3d.material(
            s3d.at(s3d.box(f"ridge_trim_{k}", CELL - 200, 80, RISE), x=0, y=(LONG / 4 - 20) * (k % 2), z=SLAB_H + 2690 - RISE / 2),
            *WOOD)
        pitch_objs.append(trim)

    return s3d.group("c12_timber_cabin", deck, *pitch_objs)


PIECE_META = {"mass_kg": {"foundation_deck": 270.0}, "no_collider": [f"ridge_trim_{k}" for k in range(4)]}
