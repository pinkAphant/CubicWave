"""plant_stand_midcentury_walnut — elevated mid-century walnut plant stand.

340x340x540mm, floor z=0. Four slim tapered walnut legs (walnut #5B3B22)
joined by an X-cross stretcher at z=180 beneath a 14-facet chamfered round
top tray (d=340 h=26 at z=514..540, supports pots to d=300).
"""
import math
import sand3d as s3d

W, D, H = 340, 340, 540
WALNUT = ("walnut", "#5B3B22")

LEG_XY = 120


def diag_pts(sign, c, t):
    base = [(-c - t, -c + t), (-c + t, -c - t),
            (c + t, c - t), (c - t, c + t)]
    if sign > 0:
        return base
    return [(-y, x) for x, y in base]


def diag_bar(name, sign):
    return s3d.extrude(name, s3d.poly(diag_pts(sign, 140, 11)), 22)


def build():
    parts = []
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        leg = s3d.loft(
            "leg_%d" % i,
            s3d.at(s3d.rect(32, 32), x=sx * LEG_XY, y=sy * LEG_XY, z=0),
            s3d.at(s3d.rect(20, 20), x=sx * LEG_XY, y=sy * LEG_XY, z=522))
        parts.append(s3d.material(leg, *WALNUT))

    for i, sign in enumerate((1, -1)):
        bar = s3d.material(s3d.at(diag_bar("stretcher_%d" % i, sign),
                                  z=165 + i * 8), *WALNUT)
        parts.append(bar)

    with s3d.facets(16):
        tray = s3d.material(
            s3d.at(s3d.chamfer(s3d.cylinder("top_tray", 340, 26), 6,
                               edges="all"), z=514), *WALNUT)

    return s3d.assembly("plant_stand_midcentury_walnut", *parts, tray)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_stand_midcentury_walnut.glb")
