"""ss_wall_straight — C12 station wall: 3000 x 200 x 3000, Y in [-100, +100].

Stacked full-thickness colour bands, no cuts: slate plinth (z 0..150), chalk
body (z 150..1400), teal stripe (z 1400..1500) and a chalk top band
(z 1500..3000) with an 8 mm chamfered top rim.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
TEAL = ("painted_metal", "#16A89B")


def build():
    plinth = s3d.material(s3d.box("wall_plinth", 3000, 200, 150), *SLATE)
    wall = s3d.material(s3d.at(s3d.box("wall", 3000, 200, 1250), z=150),
                        *CHALK, roughness=0.9)
    stripe = s3d.material(s3d.at(s3d.box("wall_stripe", 3000, 200, 100), z=1400), *TEAL)
    top = s3d.material(
        s3d.at(s3d.chamfer(s3d.box("wall_top", 3000, 200, 1500), 8, "top side"), z=1500),
        *CHALK, roughness=0.9)

    return s3d.assembly("ss_wall_straight", plinth, wall, stripe, top)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_wall_straight_3x3.glb")
