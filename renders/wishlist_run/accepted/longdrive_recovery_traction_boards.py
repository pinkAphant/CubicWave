"""Pair of off-road sand recovery traction boards with waffle grid and grab cutouts."""
import sand3d as s3d

ORANGE = ("plastic", "#D85824")
DARK = ("plastic", "#282C30")


def build():
    parts = []
    with s3d.facets(8):
        for side, bx in [("left", -85), ("right", 85)]:
            board = s3d.at(s3d.material(s3d.box(f"traction_board_{side}", 140, 1140, 24), *ORANGE), x=bx, z=0)
            parts.append(board)
            for i in range(6):
                sy = -420 + i * 168
                parts.append(s3d.at(s3d.material(s3d.box(f"tooth_{side}_{i}", 120, 24, 14), *DARK), x=bx, y=sy, z=24))
            for i in range(3):
                sy = -320 + i * 320
                parts.append(s3d.at(s3d.material(s3d.box(f"grab_{side}_{i}", 160, 110, 12), *DARK), x=bx, y=sy, z=12))
    return s3d.assembly("longdrive_recovery_traction_boards", *parts)
