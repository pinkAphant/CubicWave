"""Tri-track walnut cribbage board seated at z=0 with brass and chrome scoring pegs."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
BRASS = ("brass", "#C49C42")
CHROME = ("chrome", "#C0C8D0")


def build():
    parts = []
    # Main walnut board (360 x 96 x 24)
    board = s3d.at(s3d.material(s3d.box("cribbage_board", 360, 96, 24), *WALNUT), z=0)
    parts.append(board)

    # 3 recessed brass scoring tracks along Y = -24, 0, +24
    with s3d.facets(8):
        for i, ty in enumerate((-24, 0, 24)):
            track = s3d.at(
                s3d.material(s3d.box(f"scoring_track_{i}", 320, 10, 10), *BRASS),
                x=0,
                y=ty,
                z=16,
            )
            parts.append(track)

        # 4 scoring pegs inserted into tracks (z=20..48 -> total Z=48)
        peg_specs = [
            ("peg_brass_1", -120, -24, BRASS),
            ("peg_chrome_2", -40, 0, CHROME),
            ("peg_brass_3", 40, 24, BRASS),
            ("peg_chrome_4", 120, 0, CHROME),
        ]
        for name, px, py, mat in peg_specs:
            peg = s3d.at(
                s3d.material(s3d.cylinder(name, 10, 28), *mat),
                x=px,
                y=py,
                z=20,
            )
            parts.append(peg)

    return s3d.assembly("cribbage_board_pegs", *parts)
