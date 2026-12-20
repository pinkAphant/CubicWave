"""Pedestal walnut chess table with inlaid board and full set of turned pieces."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
BIRCH = ("birch", "#D8B982")
PIECE_LIGHT = ("birch", "#E6D2AC")
PIECE_DARK = ("walnut", "#2D1B10")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_foot", 480, 48), *WALNUT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_column", 160, 612), *WALNUT), z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tabletop_rim", 680, 44), *WALNUT), z=660))
        parts.append(s3d.at(s3d.material(s3d.box("birch_chessboard", 480, 480, 16), *BIRCH), z=704))
        # 32 simplified Staunton pieces (8 x 4)
        for row in range(4):
            for col in range(8):
                x = -180 + col * 51
                y = -180 + row * 51
                mat = PIECE_LIGHT if (row + col) % 2 == 0 else PIECE_DARK
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"pawn_{row}_{col}", 26, 36), *mat), x=x, y=y, z=720))

    return s3d.assembly("cozy_chess_table_walnut_pieces", *parts)
