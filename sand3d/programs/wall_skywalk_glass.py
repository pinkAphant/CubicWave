"""Dreamcast tower skywalk glass bay: steel truss frame, cyan glazing, handrail.

3000 x 200 x 3000 wall module (Y in [-100, +100], Y_max = +100 interior flush).
Top and bottom steel truss chords with end columns, full-height crystal-cyan glass
bay, brushed steel handrail spanning inside and outside, and glowing cyan floor strip.
"""
import sand3d as s3d

W, H, T = 3000, 3000, 200
CHORD_H, COL_W = 220, 140
STEEL_MAT = ("steel", "#2a3340")
GLASS_MAT = ("glass", "#3cd4f2")
GLOW_MAT = ("light", "#28f0ff")

PIECE_META = {"no_collider": ["handrail", "guide_glow"]}


def build():
    bay_w = W - 2 * COL_W
    bay_h = H - 2 * CHORD_H

    truss_bot = s3d.material(
        s3d.at(s3d.box("truss_bot", W, T, CHORD_H), y=0, z=0),
        *STEEL_MAT,
    )
    truss_top = s3d.material(
        s3d.at(s3d.box("truss_top", W, T, CHORD_H), y=0, z=H - CHORD_H),
        *STEEL_MAT,
    )
    col_l = s3d.material(
        s3d.at(s3d.box("col_l", COL_W, T, bay_h), x=-(W / 2 - COL_W / 2), y=0, z=CHORD_H),
        *STEEL_MAT,
    )
    col_r = s3d.material(
        s3d.at(s3d.box("col_r", COL_W, T, bay_h), x=+(W / 2 - COL_W / 2), y=0, z=CHORD_H),
        *STEEL_MAT,
    )

    sky_glass = s3d.material(
        s3d.at(s3d.box("sky_glass", bay_w, 60, bay_h), y=20, z=CHORD_H),
        *GLASS_MAT, opacity=0.45,
    )
    handrail = s3d.material(
        s3d.at(s3d.box("handrail", bay_w, 140, 50), y=0, z=1020),
        "brushed_steel",
    )
    guide_glow = s3d.material(
        s3d.at(s3d.box("guide_glow", bay_w, 24, 40), y=-88, z=CHORD_H),
        *GLOW_MAT, emission=0.9,
    )

    return s3d.assembly("wall_skywalk_glass", truss_bot, truss_top, col_l, col_r,
                        sky_glass, handrail, guide_glow)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_skywalk_glass_3x3.glb")
