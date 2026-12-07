"""ss_wall_glass — 3000 x 200 x 3000 glazed wall section.

Chalk lower band (z 0..900) and slate top band (z 2900..3000) carry three
steel mullion posts 80 x 200 x 2000 (z 900..2900) at x -1460/0/+1460, joined
as wall_mullions; one 2840 x 24 x 2000 glass pane (opacity 0.28, no_collider
wall_glass_pane) spans the glazing line. No cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
STEEL = ("steel", "#a8abb0")
GLASS = ("glass", "#cfe8ff")

PIECE_META = {"no_collider": ["wall_glass_pane"]}


def build():
    lower = s3d.material(s3d.box("wall_lower", 3000, 200, 900), *CHALK, roughness=0.9)
    top = s3d.material(s3d.at(s3d.box("wall_top", 3000, 200, 100), z=2900), *SLATE)
    mullions = s3d.material(s3d.box("wall_mullions", 80, 200, 2000), *STEEL)
    for x in (-1460, 1460):
        mullions = s3d.join(
            mullions,
            s3d.material(s3d.at(s3d.box("mullion", 80, 200, 2000), x=x), *STEEL))
    pane = s3d.material(s3d.at(s3d.box("wall_glass_pane", 2840, 24, 2000), z=900),
                        *GLASS, opacity=0.28)

    return s3d.assembly("ss_wall_glass", lower, top, mullions, pane)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_wall_glass_3x0.2x3.glb")
