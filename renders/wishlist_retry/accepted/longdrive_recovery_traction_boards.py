"""Pair of off-road sand recovery traction boards with waffle grid and grab cutouts."""
import sand3d as s3d

ORANGE = ("plastic", "#D85824")
DARK = ("plastic", "#282C30")


def build():
    parts = []
    for side, bx in [("left", -85), ("right", 85)]:
        board = s3d.at(s3d.material(s3d.box(f"traction_board_{side}", 150, 1140, 24), *ORANGE), x=bx, z=0)
        parts.append(board)
        for i in range(6):
            rib = s3d.at(s3d.material(s3d.box(f"tread_rib_{side}_{i}", 130, 24, 12), *DARK), x=bx, y=-420 + i * 168, z=24)
            parts.append(rib)
    return s3d.assembly("longdrive_recovery_traction_boards", *parts)
