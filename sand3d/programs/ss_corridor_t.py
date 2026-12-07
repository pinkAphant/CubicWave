"""ss_corridor_t — 3000 x 3000 x 3000 T junction, mouths at -X/+X/+Y.

Floor and ceiling span the full tile. South wall along X at y = -1400 spans
x -1500..1500 (full, sealing -Y); two north stubs along Y at x = +/-1400 span
y 1300..1500 (200 x 200 x 2600), sealing the corners so all three mouths are
2600 clear. Five boxes, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")


def build():
    floor = s3d.material(s3d.box("corridor_floor", 3000, 3000, 200), *CHALK, roughness=0.9)
    ceiling = s3d.material(
        s3d.at(s3d.box("corridor_ceiling", 3000, 3000, 200), z=2800), *CHALK, roughness=0.9)

    south = s3d.material(
        s3d.at(s3d.box("corridor_wall_ym", 3000, 200, 2600), y=-1400, z=200), *CHALK, roughness=0.9)
    stub_w = s3d.material(
        s3d.at(s3d.box("corridor_wall_stub_w", 200, 200, 2600), x=-1400, y=1400, z=200),
        *CHALK, roughness=0.9)
    stub_e = s3d.material(
        s3d.at(s3d.box("corridor_wall_stub_e", 200, 200, 2600), x=1400, y=1400, z=200),
        *CHALK, roughness=0.9)

    return s3d.assembly("ss_corridor_t", floor, ceiling, south, stub_w, stub_e)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_corridor_t_3x3x3.glb")
