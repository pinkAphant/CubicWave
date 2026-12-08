"""ev_tailgate_games_cornhole_board_pair — 1450x1250x320 mm stylized low-poly tailgate games (cornhole board pair).

Pair of regulation 600x1200 mm sloped `pine` (#c4965a) cornhole boards with 150 mm target holes,
folding legs, and 8 `fabric` (#d8382c) beanbags. Author in mm with `s3d.facets(12)` (<= 480 tris)
and distinct named sand3d materials.
"""
import sand3d as s3d

PINE = ("pine", "#c4965a")
FABRIC = ("fabric", "#d8382c")
STEEL = ("steel", "#3a3f45")

W, D, H = 1450, 1250, 320


def build():
    s3d.facets(12)
    parts = []
    for i, xc in enumerate((-362, 362)):
        board = s3d.material(s3d.box(f"cornhole_board_{i}", 600, 1200, 30), *PINE)
        board = s3d.at(board, x=xc, z=145, rx=10)
        board = s3d.hole(board, 150, on=(xc, -420), depth=60)
        parts.append(board)
        for j, (lx, ly) in enumerate(((-220, -480), (220, -480), (-220, 480), (220, 480))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}_{j}", 40, 40, 150), *STEEL),
                                x=xc + lx, y=ly, z=0))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"beanbag_{i}", 110, 110, 40), *FABRIC),
                            x=-620 + (i % 4) * 130, y=-520 + (i // 4) * 130, z=0))
    return s3d.assembly("ev_tailgate_games_cornhole_board_pair", *parts)
