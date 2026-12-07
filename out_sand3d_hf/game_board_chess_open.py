"""Open mid-game chunky chess board (420x420x92mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3B20")
BIRCH = ("birch", "#E2C99E")
IVORY = ("ceramic", "#F3EEE2")
EBONY = ("walnut", "#2B211B")


def make_piece(name, mat, px, py, height):
    base = s3d.at(s3d.material(s3d.cylinder(f"{name}_base", 30, 14), *mat), x=px, y=py, z=24)
    shaft = s3d.at(s3d.material(s3d.cone(f"{name}_shaft", 22, height - 14, d2=14), *mat), x=px, y=py, z=36)
    return [base, shaft]


def build():
    board_frame = s3d.at(s3d.material(s3d.box("walnut_board_frame", 420, 420, 22), *WALNUT), x=0, y=0, z=0)
    playfield = s3d.at(s3d.material(s3d.box("birch_playfield", 368, 368, 10), *BIRCH), x=0, y=0, z=14)
    parts = [board_frame, playfield]

    # 8x8 checkered grid (32 walnut tiles)
    sq = 46
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 1:
                tx = (c - 3.5) * sq
                ty = (r - 3.5) * sq
                parts.append(s3d.at(s3d.material(s3d.box(f"w_tile_{r}_{c}", sq - 2, sq - 2, 10), *WALNUT), x=tx, y=ty, z=16))

    # 16 faceted 6-gon chess pieces (8 ivory, 8 ebony, king reaches z=92)
    ivory_specs = [
        ("wk", 0.5, -3.5, 68), ("wq", -0.5, -3.5, 62), ("wr1", -3.5, -3.5, 50), ("wr2", 3.5, -3.5, 50),
        ("wp1", -1.5, -1.5, 40), ("wp2", 0.5, -1.5, 40), ("wp3", 2.5, -2.5, 40), ("wn1", -2.5, -2.5, 52),
    ]
    ebony_specs = [
        ("bk", 0.5, 3.5, 68), ("bq", -0.5, 3.5, 62), ("br1", -3.5, 3.5, 50), ("br2", 3.5, 3.5, 50),
        ("bp1", -1.5, 1.5, 40), ("bp2", 0.5, 1.5, 40), ("bp3", 2.5, 2.5, 40), ("bn1", -2.5, 2.5, 52),
    ]
    with s3d.facets(6):
        for name, cx, cy, h in ivory_specs:
            parts.extend(make_piece(name, IVORY, cx * sq, cy * sq, h))
        for name, cx, cy, h in ebony_specs:
            parts.extend(make_piece(name, EBONY, cx * sq, cy * sq, h))

    return s3d.assembly("game_board_chess_open", *parts)
