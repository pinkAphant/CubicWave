"""Stylized low-poly field scoreboard with twin I-beam posts and amber digit clusters."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
GREEN = ("painted_metal", "#183828")
AMBER = ("light", "#FF9820")

WIDTH = 2800
DEPTH = 480
HEIGHT = 2650


def build():
    parts = []
    # Twin I-beam posts seated at z=0
    for side, px in [("left", -1150), ("right", 1150)]:
        base = s3d.at(s3d.material(s3d.box(f"post_base_{side}", 320, DEPTH, 40), *STEEL), x=px, z=0)
        web = s3d.at(s3d.material(s3d.box(f"post_web_{side}", 60, 120, 1220), *STEEL), x=px, z=40)
        flange_f = s3d.at(s3d.material(s3d.box(f"post_flange_f_{side}", 220, 30, 1220), *STEEL), x=px, y=-75, z=40)
        flange_b = s3d.at(s3d.material(s3d.box(f"post_flange_b_{side}", 220, 30, 1220), *STEEL), x=px, y=75, z=40)
        parts.extend([base, web, flange_f, flange_b])

    # Main scoreboard box (2800 x 1450 x 320) at z=1200..2650
    board = s3d.at(s3d.material(s3d.box("scoreboard_board", WIDTH, 320, 1450), *GREEN), y=40, z=1200)
    parts.append(board)

    # Amber digit clusters & score panels on front face (y = -120)
    for idx, (dx, dz, dw, dh) in enumerate([
        (-820, 1820, 420, 260),
        (0, 1820, 420, 260),
        (820, 1820, 420, 260),
        (-820, 1420, 320, 180),
        (0, 1420, 320, 180),
        (820, 1420, 320, 180),
    ]):
        panel = s3d.at(s3d.material(s3d.box(f"score_panel_{idx}", dw, 24, dh), *AMBER), x=dx, y=-132, z=dz)
        parts.append(panel)

    return s3d.assembly("ev_scoreboard_field_scoreboard", *parts)
