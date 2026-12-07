"""curtain_rod_brass_1400 — standalone brass curtain rod with ball finials.

1460x115x76mm, wall back at +Y, front at -Y. Two projecting brass wall
brackets (x=+/-620mm, depth to y=+57, brass #CCA03D) cradling a 10-facet
horizontal pole (d=28mm L=1340mm, s3d.facets(10)) capped on +/-X ends by two
10-facet spherical finials (d=68mm) and 12 spaced curtain rings.
"""
import sand3d as s3d

W, T, H = 1460, 115, 76
BRASS = ("brass", "#CCA03D")

POLE_Z = 38


def build():
    with s3d.facets(10):
        pole = s3d.material(
            s3d.at(s3d.cylinder("brass_pole", 28, 1360), x=-680, z=POLE_Z,
                   ry=90), *BRASS,
        )
    with s3d.facets(6):
        finial_l = s3d.material(
            s3d.at(s3d.sphere("finial_l", 68), x=-701, z=2), *BRASS,
        )
        finial_r = s3d.material(
            s3d.at(s3d.sphere("finial_r", 68), x=701, z=2), *BRASS,
        )

    parts = [pole, finial_l, finial_r]
    for i in range(12):
        x = -605 + i * (1210 - 110) / 11
        parts.append(s3d.material(
            s3d.at(s3d.box("curtain_ring_%02d" % i, 14, 34, 20), x=x, y=0,
                   z=POLE_Z - 17), *BRASS,
        ))
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        arm = s3d.material(
            s3d.at(s3d.box("bracket_arm_" + tag, 24, 90, 14), x=sx * 620,
                   y=-12, z=POLE_Z - 7), *BRASS,
        )
        plate = s3d.material(
            s3d.at(s3d.box("bracket_plate_" + tag, 24, 28, 76), x=sx * 620,
                   y=44, z=0), *BRASS,
        )
        parts.extend((arm, plate))
    return s3d.assembly("curtain_rod_brass_1400", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/curtain_rod_brass_1400.glb")
