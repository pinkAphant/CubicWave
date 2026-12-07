"""ss_room_open_corner — 3000 x 3000 x 3000 cell shell, two adjacent walls.

Floor slab (z 0..200), ceiling slab (z 2800..3000); north wall spans
x -1300..1500, west wall y -1500..1300 (both 2800 long, z 200..2800) and an
orange stanchion 200 x 200 x 2600 fills the x -1500..-1300 / y 1300..1500
junction so every face abuts instead of overlapping. Five boxes, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
ORANGE = ("painted_metal", "#D85A2A")


def build():
    floor = s3d.material(s3d.box("room_floor", 3000, 3000, 200), *CHALK, roughness=0.9)
    ceiling = s3d.material(s3d.at(s3d.box("room_ceiling", 3000, 3000, 200), z=2800),
                           *CHALK, roughness=0.9)
    wall_n = s3d.material(s3d.at(s3d.box("room_wall_n", 2800, 200, 2600), x=100, y=1400, z=200),
                          *CHALK, roughness=0.9)
    wall_w = s3d.material(s3d.at(s3d.box("room_wall_w", 200, 2800, 2600), x=-1400, y=-100, z=200),
                          *CHALK, roughness=0.9)
    stanchion = s3d.material(
        s3d.at(s3d.box("corner_stanchion", 200, 200, 2600), x=-1400, y=1400, z=200), *ORANGE)

    return s3d.assembly("ss_room_open_corner", floor, ceiling, wall_n, wall_w, stanchion)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_room_open_corner_3x3x3.glb")
