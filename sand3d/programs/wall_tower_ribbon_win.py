"""Dreamcast tower ribbon window wall: continuous azure glazing with aluminium sunshade.

3000 x 220 x 3000 wall module (Y in [-120, +100], Y_max = +100 interior flush).
Lower and upper precast concrete spandrels framing a continuous horizontal ribbon
window with brushed aluminium sill, proud 20 mm sunshade brow, and twin mullions.
"""
import sand3d as s3d

W, H = 3000, 3000
SILL_Z, BROW_Z = 1000, 2140
TRIM_H = 60
SPANDREL_MAT = ("concrete", "#e2e5ea")
GLASS_MAT = ("glass", "#2894dc")
ALU_MAT = ("aluminium", "#cfd6df")

PIECE_META = {"no_collider": ["mullions"]}


def build():
    spandrel_lo = s3d.material(
        s3d.at(s3d.box("spandrel_lo", W, 200, SILL_Z), y=0, z=0),
        *SPANDREL_MAT,
    )
    spandrel_hi = s3d.material(
        s3d.at(s3d.box("spandrel_hi", W, 200, H - (BROW_Z + TRIM_H)),
               y=0, z=BROW_Z + TRIM_H),
        *SPANDREL_MAT,
    )

    win_z = SILL_Z + TRIM_H
    win_h = BROW_Z - win_z
    glass_ribbon = s3d.material(
        s3d.at(s3d.box("glass_ribbon", W, 120, win_h), y=40, z=win_z),
        *GLASS_MAT, opacity=0.65,
    )

    sill_alu = s3d.material(
        s3d.at(s3d.box("sill_alu", W, 210, TRIM_H), y=-5, z=SILL_Z),
        *ALU_MAT,
    )
    brow_alu = s3d.material(
        s3d.at(s3d.box("brow_alu", W, 220, TRIM_H), y=-10, z=BROW_Z),
        *ALU_MAT,
    )

    mull_l = s3d.material(
        s3d.at(s3d.box("mullions", 40, 140, win_h), x=-500, y=-20, z=win_z),
        *ALU_MAT,
    )
    mull_r = s3d.material(
        s3d.at(s3d.box("mull_r", 40, 140, win_h), x=+500, y=-20, z=win_z),
        *ALU_MAT,
    )
    mullions = s3d.join(mull_l, mull_r)

    return s3d.assembly("wall_tower_ribbon_win", spandrel_lo, spandrel_hi,
                        glass_ribbon, sill_alu, brow_alu, mullions)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_tower_ribbon_win_3x3.glb")
