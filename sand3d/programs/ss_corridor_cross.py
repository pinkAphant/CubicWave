"""ss_corridor_cross — 3000 x 3000 x 3000 four-way junction.

Floor and ceiling span the full tile; four 400 x 400 x 2600 corner piers
(x, y in +/-[1100, 1500], z 200..2800) leave four mouths 2200 clear between
the pier inner faces. Six boxes, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")


def build():
    floor = s3d.material(s3d.box("corridor_floor", 3000, 3000, 200), *CHALK, roughness=0.9)
    ceiling = s3d.material(
        s3d.at(s3d.box("corridor_ceiling", 3000, 3000, 200), z=2800), *CHALK, roughness=0.9)

    piers = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            tag = f"{'n' if sy > 0 else 's'}{'e' if sx > 0 else 'w'}"
            pier = s3d.material(
                s3d.at(s3d.box(f"corridor_pier_{tag}", 400, 400, 2600),
                       x=1300 * sx, y=1300 * sy, z=200), *CHALK, roughness=0.9)
            piers.append(pier)

    return s3d.assembly("ss_corridor_cross", floor, ceiling, *piers)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_corridor_cross_3x3x3.glb")
