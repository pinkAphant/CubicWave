"""ss_room_cell — C12 full cell shell: 3000 x 3000 x 3000 chalk box room.

Floor slab (z 0..200), ceiling slab (z 2800..3000) and four 200 mm walls
(z 200..2800): north/south walls run the full 3000 along X, east/west walls
span y -1300..1300 between them so no corner faces are coplanar. Six chalk
boxes, no cuts, chamfer-free.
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
    wall_e = s3d.material(s3d.at(s3d.box("room_wall_e", 200, 2600, 2600), x=1400, z=200),
                          *CHALK, roughness=0.9)
    wall_w = s3d.material(s3d.at(s3d.box("room_wall_w", 200, 2600, 2600), x=-1400, z=200),
                          *CHALK, roughness=0.9)

    return s3d.assembly("ss_room_cell", floor, ceiling, wall_n, wall_s, wall_e, wall_w)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_room_cell_3x3x3.glb")
