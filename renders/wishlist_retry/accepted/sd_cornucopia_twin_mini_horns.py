"""Symmetrical pair of mini harvest cornucopias on a walnut runner board."""
import sand3d as s3d

WALNUT = ("walnut", "#6B4226")
OAK = ("oak", "#9E703E")
ORANGE = ("plastic", "#E66E20")
BRASS = ("brass", "#D4A23E")


def build():
    parts = []
    # Walnut runner board (620 x 260 x 24 at z=0)
    board = s3d.at(s3d.material(s3d.box("walnut_runner_board", 620, 260, 24), *WALNUT), z=0)
    parts.append(board)

    # Two facing oak woven horns (z=24..220)
    with s3d.facets(8):
        for side, hx, ry in (("left", -160, 18), ("right", 160, -18)):
            horn = s3d.at(
                s3d.material(s3d.cone(f"oak_horn_{side}", 120, 196, d2=24), *OAK),
                x=hx, z=24, ry=ry,
            )
            parts.append(horn)

    # Orange gourds spilling from the horns
    with s3d.facets(6):
        for side, gx, gy in (("left", -120, -40), ("right", 120, -40), ("center", 0, 40)):
            gourd = s3d.at(
                s3d.material(s3d.sphere(f"orange_gourd_{side}", 68), *ORANGE),
                x=gx, y=gy, z=24,
            )
            parts.append(gourd)

    # Brass wheat stalks rising from the center
    with s3d.facets(4):
        for i, wx in enumerate((-40, 0, 40)):
            stalk = s3d.at(
                s3d.material(s3d.cylinder(f"brass_wheat_stalk_{i}", 14, 140), *BRASS),
                x=wx, y=60, z=24,
            )
            parts.append(stalk)

    return s3d.assembly("sd_cornucopia_twin_mini_horns", *parts)
