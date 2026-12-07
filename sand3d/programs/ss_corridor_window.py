"""ss_corridor_window — 3000 x 3000 x 3000 straight corridor, viewport in north wall.

Straight anatomy (floor z 0..200, ceiling z 2800..3000, plain south wall at
y = -1400); the north wall at y = +1400 carries a 1600 x 1200 viewport
(x -800..800, z 1100..2300) built from four parts: bottom panel (z 200..1100),
top panel (z 2300..2800) and side panels x +/-[800, 1500] (z 1100..2300).
A clear glass pane 1600 x 24 x 1200 sits in the reveal (no_collider). Eight
boxes, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
GLASS = ("glass", "#cfe8ff")

PIECE_META = {"no_collider": ["corridor_pane"]}


def build():
    floor = s3d.material(s3d.box("corridor_floor", 3000, 3000, 200), *CHALK, roughness=0.9)
    ceiling = s3d.material(
        s3d.at(s3d.box("corridor_ceiling", 3000, 3000, 200), z=2800), *CHALK, roughness=0.9)
    south = s3d.material(
        s3d.at(s3d.box("corridor_wall_ym", 3000, 200, 2600), y=-1400, z=200), *CHALK, roughness=0.9)

    panel_bottom = s3d.material(
        s3d.at(s3d.box("panel_bottom", 3000, 200, 900), y=1400, z=200), *CHALK, roughness=0.9)
    panel_top = s3d.material(
        s3d.at(s3d.box("panel_top", 3000, 200, 500), y=1400, z=2300), *CHALK, roughness=0.9)
    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", 700, 200, 1200), x=-1150, y=1400, z=1100), *CHALK, roughness=0.9)
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", 700, 200, 1200), x=1150, y=1400, z=1100), *CHALK, roughness=0.9)

    pane = s3d.material(
        s3d.at(s3d.box("corridor_pane", 1600, 24, 1200), y=1400, z=1100), *GLASS, opacity=0.28)

    return s3d.assembly("ss_corridor_window", floor, ceiling, south,
                        panel_bottom, panel_top, panel_left, panel_right, pane)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_corridor_window_3x3x3.glb")
