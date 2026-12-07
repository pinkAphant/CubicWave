"""ss_room_cell_door — 3000 x 3000 x 3000 cell, EAST wall with a 1200 x 2100 doorway.

East wall (x 1300..1500) splits into panel_left (y -1300..-600), panel_right
(y 600..1300) and lintel (y -600..600, z 2300..2800) around the y -600..600 /
z 200..2300 opening. Full-thickness orange liners line the reveal: 40 mm jamb
strips (z 200..2260) and a 40 mm head strip (z 2260..2300). No cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
ORANGE = ("painted_metal", "#D85A2A")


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
    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", 200, 700, 2600), x=1400, y=-950, z=200),
        *CHALK, roughness=0.9)
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", 200, 700, 2600), x=1400, y=950, z=200),
        *CHALK, roughness=0.9)
    lintel = s3d.material(s3d.at(s3d.box("lintel", 200, 1200, 500), x=1400, z=2300),
                          *CHALK, roughness=0.9)
    liner_l = s3d.material(s3d.at(s3d.box("door_liner_l", 200, 40, 2060), x=1400, y=-620, z=200),
                           *ORANGE)
    liner_r = s3d.material(s3d.at(s3d.box("door_liner_r", 200, 40, 2060), x=1400, y=620, z=200),
                           *ORANGE)
    liner_head = s3d.material(s3d.at(s3d.box("door_liner_head", 200, 1200, 40), x=1400, z=2260),
                              *ORANGE)

    return s3d.assembly("ss_room_cell_door", floor, ceiling, wall_n, wall_s, wall_w,
                        panel_left, panel_right, lintel, liner_l, liner_r, liner_head)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_room_cell_door_3x3x3.glb")
