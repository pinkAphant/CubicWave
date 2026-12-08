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
    with s3d.facets(12):
        for side, px in [("left", -1150), ("right", 1150)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"scoreboard_foot_{side}", 320, DEPTH, 60), *STEEL), x=px, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"scoreboard_post_{side}", 120, 120, 1250), *STEEL), x=px, z=60))
            parts.append(s3d.at(s3d.material(s3d.box(f"scoreboard_post_cap_{side}", 220, 220, 40), *STEEL), x=px, z=1270))

        board = s3d.at(s3d.material(s3d.box("scoreboard_board", WIDTH, 180, 1450), *GREEN), y=40, z=1200)
        parts.append(board)

        # Amber digit clusters: home/away scores, inning, and outs
        for name, dx, dz, w, h in [
            ("score_home", -780, 1750, 340, 320),
            ("score_away", 780, 1750, 340, 320),
            ("inning_display", 0, 1920, 260, 180),
            ("outs_display", 0, 1480, 220, 140),
        ]:
            parts.append(s3d.at(s3d.material(s3d.box(f"scoreboard_{name}", w, 30, h), *AMBER), x=dx, y=-65, z=dz))

    return s3d.assembly("ev_scoreboard_field_scoreboard", *parts)
