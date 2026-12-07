"""Metric outdoor court scoreboard with two posts and non-colliding lamp digits."""
import sand3d as s3d
from court_kit import STEEL, DARK, ORANGE, WHITE, court_meta, at_box

PIECE_META = court_meta("court_scoreboard", "metric", "court.scoreboard_foundation", displayMm=[2400, 1100], serviceSide="rear")
PIECE_META["no_collider"] = ["score_home", "score_away", "score_period"]


def build():
    parts = [
        s3d.material(at_box("scoreboard_post_l", 140, 140, 2500, x=-900), *STEEL),
        s3d.material(at_box("scoreboard_post_r", 140, 140, 2500, x=900), *STEEL),
        s3d.material(at_box("scoreboard_panel", 2400, 220, 1100, z=1450), *DARK),
        s3d.material(at_box("score_home", 650, 25, 420, x=-620, y=-125, z=1770), *ORANGE),
        s3d.material(at_box("score_away", 650, 25, 420, x=620, y=-125, z=1770), *ORANGE),
        s3d.material(at_box("score_period", 360, 25, 220, y=-125, z=1510), *WHITE),
    ]
    return s3d.assembly("court_scoreboard", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/court_scoreboard.glb")
