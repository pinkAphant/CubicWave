"""Tilted wooden jigsaw puzzle easel board with sorting drawers and half-built puzzle."""
import sand3d as s3d

OAK = ("oak", "#B58352")
FELT = ("fabric", "#2E5A52")
BRASS = ("brass", "#D8A84E")
PIECE_COLORS = [
    ("fabric", "#E63946"),
    ("fabric", "#457B9D"),
    ("fabric", "#F4A261"),
    ("fabric", "#2A9D8F"),
    ("fabric", "#E9C46A"),
    ("fabric", "#9B5DE5"),
]


def build():
    parts = []
    # 4 side sorting trays seated at z=0
    for i, tx in enumerate((-320, 320)):
        for j, ty in enumerate((-160, 0, 160)):
            tray = s3d.at(
                s3d.material(s3d.box(f"sorting_tray_{i}_{j}", 120, 140, 48), *OAK),
                x=tx,
                y=ty,
                z=0,
            )
            parts.append(tray)

    # Main tilted oak board (760 x 540 x 85)
    board = s3d.at(
        s3d.material(s3d.box("puzzle_board", 760, 540, 36), *OAK),
        z=24,
        rx=6,
    )
    felt_mat = s3d.at(
        s3d.material(s3d.box("felt_mat", 700, 480, 12), *FELT),
        z=58,
        rx=6,
    )
    parts.extend([board, felt_mat])

    # 4 side sorting trays seated at z=0
    for i, tx in enumerate((-320, 320)):
        for j, ty in enumerate((-160, 0, 160)):
            tray = s3d.at(
                s3d.material(s3d.box(f"sorting_tray_{i}_{j}", 120, 140, 48), *OAK),
                x=tx,
                y=ty,
                z=0,
            )
            parts.append(tray)

    # Colorful fabric puzzle clusters on the board
    with s3d.facets(6):
        for i in range(12):
            px = -240 + (i % 4) * 160
            py = -140 + (i // 4) * 140
            pz = 62 + py * 0.104
            piece = s3d.material(s3d.cylinder(f"puzzle_piece_{i}", 64, 16), *PIECE_COLORS[i % len(PIECE_COLORS)])
            parts.append(s3d.at(piece, x=px, y=py, z=pz))

    return s3d.assembly("cozy_jigsaw_puzzle_board_tilted", *parts)
