"""ss_room_cell_window — 3000 x 3000 x 3000 cell, EAST wall with a 1600 x 1200 viewport.

East wall (x 1300..1500) splits into four chalk panels around the
y -800..800 / z 1100..2300 opening; a 1600 x 24 x 1200 glass pane (opacity
0.28, no_collider room_pane) fills it mid-thickness. No cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
GLASS = ("glass", "#cfe8ff")

PIECE_META = {"no_collider": ["room_pane"]}


def build():
    floor = s3d.material(s3d.box("room_floor", 3000, 3000, 200), *CHALK, roughness=0.9)
    ceiling = s3d.material(s3d.at(s3d.box("room_ceiling", 3000, 3000, 200), z=2800),
                           *CHALK, roughness=0.9)
    wall_n = s3d.material(s3d.at(s3d.box("room_wall_n", 3000, 200, 2600), y=1400, z=200),
                          *CHALK, roughness=0.9)
    wall_s = s3d.material(s3d.at(s3d.box("room_wall_s", 3000, 200, 2600), y=-1400, z=200),
                          *CHALK, roughness=0.9)
    wall_w = s3d.material(s3d.at(s3d.box("room_wall_w", 200, 2600, 2600), x=-1400, z=200),
                          *CHALK, roughness=0.9)
    panel_below = s3d.material(
        s3d.at(s3d.box("wall_panel_below", 200, 2600, 900), x=1400, z=200),
        *CHALK, roughness=0.9)
    panel_above = s3d.material(
        s3d.at(s3d.box("wall_panel_above", 200, 2600, 500), x=1400, z=2300),
        *CHALK, roughness=0.9)
    panel_left = s3d.material(
        s3d.at(s3d.box("wall_panel_left", 200, 500, 1200), x=1400, y=-1050, z=1100),
        *CHALK, roughness=0.9)
    panel_right = s3d.material(
        s3d.at(s3d.box("wall_panel_right", 200, 500, 1200), x=1400, y=1050, z=1100),
        *CHALK, roughness=0.9)
    pane = s3d.material(s3d.at(s3d.box("room_pane", 24, 1600, 1200), x=1400, z=1100),
                        *GLASS, opacity=0.28)

    return s3d.assembly("ss_room_cell_window", floor, ceiling, wall_n, wall_s, wall_w,
                        panel_below, panel_above, panel_left, panel_right, pane)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_room_cell_window_3x3x3.glb")
