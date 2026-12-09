"""Maple-leaf wooden grazing board with cheese, grapes, crackers, and figs."""
import sand3d as s3d

OAK = ("oak", "#A47647")
BRIE = ("plastic", "#FACC15")
GRAPE = ("plastic", "#7C3AED")
CRACKER = ("oak", "#D9A05B")
FIG = ("plastic", "#4C1D95")

BOARD_H = 22


def build():
    parts = []
    with s3d.facets(8):
        # 5-lobed maple leaf board (380 x 290 x 22)
        pts = [
            (0, -145),
            (65, -145),
            (55, -85),
            (135, -95),
            (115, -30),
            (190, -10),
            (135, 35),
            (165, 95),
            (90, 75),
            (75, 145),
            (25, 105),
            (0, 145),
            (-25, 105),
            (-75, 145),
            (-90, 75),
            (-165, 95),
            (-135, 35),
            (-190, -10),
            (-115, -30),
            (-135, -95),
            (-55, -85),
            (-65, -145),
        ]
        board = s3d.at(s3d.extrude("maple_leaf_board", s3d.poly(pts), BOARD_H), z=0)
        parts.append(s3d.material(board, *OAK))

        # Brie wedge seated on board at z=22
        brie = s3d.at(s3d.wedge("brie_wedge", 110, 75, 42), x=-65, y=-25, z=BOARD_H)
        parts.append(s3d.material(brie, *BRIE))

        # Purple grapes (3 spheres)
        for i, (gx, gy) in enumerate([(65, -45), (95, -20), (75, 15)]):
            grape = s3d.at(s3d.sphere(f"grape_{i}", 36), x=gx, y=gy, z=BOARD_H)
            parts.append(s3d.material(grape, *GRAPE))

        # Oak crackers (3 stacked/offset)
        for i, (cx, cy) in enumerate([(-45, 55), (-10, 65), (-25, 35)]):
            cr = s3d.at(s3d.box(f"cracker_{i}", 48, 48, 10), x=cx, y=cy, z=BOARD_H)
            parts.append(s3d.material(cr, *CRACKER))

        # Fig halves (2)
        for i, fx in enumerate([45, 95]):
            fig = s3d.at(s3d.cylinder(f"fig_half_{i}", 44, 24), x=fx, y=55, z=BOARD_H)
            parts.append(s3d.material(fig, *FIG))

    return s3d.assembly("thx_leaf_platter_charcuterie", *parts)
