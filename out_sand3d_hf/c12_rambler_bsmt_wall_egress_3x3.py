"""c12_rambler_bsmt_wall_egress_3x3 — poured concrete basement egress wall (3000 x 250 x 3000 mm).

Poured concrete wall slab (z 0..1500) with a 1200 x 1100 mm egress window
aperture cut clear at z 1500..2600 mm. Flush concrete sill ledge fills the
bottom of the aperture (z 0..150) and a pine sill plate sits on top of the
aperture (z 2600..2620). Sloped concrete sill ledge (z 150..230) rises 80 mm
inside the aperture, leaving a 20 mm opening at the sill head.
"""
import sand3d as s3d

W, T, H = 3000, 250, 3000
CONCRETE = ("concrete", "#848582")
SILL_CONCRETE = ("concrete", "#9a9a95")
PINE = ("pine", "#c89d66")

WIN_W, WIN_H = 1200, 1100
WIN_Z = 1500
SILL_Z = 0
SILL_H = 150
SILL_TOP = SILL_Z + SILL_H
SLOPE_Z = 230
SLOPE_H = SILL_TOP - SLOPE_Z
SLOPE_T = 100

WIN_X = (-(W - WIN_W) // 2, (W - WIN_W) // 2)


def build():
    wall = s3d.material(s3d.box("bsmt_wall", W, T, H), *CONCRETE)
    wall = s3d.cut(wall, *[s3d.at(s3d.box("win_cut", WIN_W, T + 20, WIN_H), x=cx, z=WIN_Z)
                           for cx in WIN_X])

    sill_ledge = s3d.material(s3d.at(s3d.box("bsmt_sill_ledge", W, T, SLOPE_Z), z=SILL_Z),
                              *SILL_CONCRETE)
    sill_ledge = s3d.chamfer(sill_ledge, 12)
    sill_ledge = s3d.cut(sill_ledge, *[s3d.at(s3d.box("sill_relief", WIN_W, SLOPE_T + 20, SLOPE_H),
                                             x=cx, z=SLOPE_Z) for cx in WIN_X])
    sill_ledge = s3d.material(sill_ledge, *SILL_CONCRETE)

    sill_plate = s3d.material(s3d.at(s3d.box("bsmt_sill_plate", W, T, 20), z=SILL_TOP), *PINE)

    return s3d.assembly("c12_rambler_bsmt_wall_egress_3x3", wall, sill_ledge, sill_plate)
