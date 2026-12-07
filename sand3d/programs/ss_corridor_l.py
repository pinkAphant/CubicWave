"""ss_corridor_l — 3000 x 3000 x 3000 L junction, mouths at -X and +Y.

Floor and ceiling span the full tile. South wall along X at y = -1400 spans
x -1500..1500 (full); east wall along Y at x = +1400 spans y -1300..1500
(2800), flush against the south wall at the corner (no overlap); a 200 x 200
north-west stub (x -1500..-1300, y 1300..1500) seals the -X mouth's north
side. Both mouths are 2600 clear. Five boxes, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")


def build():
    floor = s3d.material(s3d.box("corridor_floor", 3000, 3000, 200), *CHALK, roughness=0.9)
    ceiling = s3d.material(
        s3d.at(s3d.box("corridor_ceiling", 3000, 3000, 200), z=2800), *CHALK, roughness=0.9)

    south = s3d.material(
        s3d.at(s3d.box("corridor_wall_ym", 3000, 200, 2600), y=-1400, z=200), *CHALK, roughness=0.9)
    east = s3d.material(
        s3d.at(s3d.box("corridor_wall_xp", 200, 2800, 2600), x=1400, y=100, z=200),
        *CHALK, roughness=0.9)
    stub_nw = s3d.material(
        s3d.at(s3d.box("corridor_wall_stub_nw", 200, 200, 2600), x=-1400, y=1400, z=200),
        *CHALK, roughness=0.9)

    return s3d.assembly("ss_corridor_l", floor, ceiling, south, east, stub_nw)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_corridor_l_3x3x3.glb")
