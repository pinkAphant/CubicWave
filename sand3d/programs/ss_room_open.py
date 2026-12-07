"""ss_room_open — 3000 x 3000 x 3000 cell shell, two opposite walls.

Floor slab (z 0..200), ceiling slab (z 2800..3000) and north/south walls
(y +/-1400, z 200..2800); the east/west sides stay open for corridor and
junction sockets. Four chalk boxes, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")


def build():
    floor = s3d.material(s3d.box("room_floor", 3000, 3000, 200), *CHALK, roughness=0.9)
    ceiling = s3d.material(s3d.at(s3d.box("room_ceiling", 3000, 3000, 200), z=2800),
                           *CHALK, roughness=0.9)
    wall_n = s3d.material(s3d.at(s3d.box("room_wall_n", 3000, 200, 2600), y=1400, z=200),
                          *CHALK, roughness=0.9)
    wall_s = s3d.material(s3d.at(s3d.box("room_wall_s", 3000, 200, 2600), y=-1400, z=200),
                          *CHALK, roughness=0.9)

    return s3d.assembly("ss_room_open", floor, ceiling, wall_n, wall_s)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_room_open_3x3x3.glb")
