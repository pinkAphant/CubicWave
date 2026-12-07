"""Dreamcast tower curtain wall: reflective sky-blue glass in brushed aluminium grid.

3000 x 200 x 3000 wall module (Y in [-100, +100], Y_max = +100 interior flush).
Full-perimeter aluminium mullion frame with two center vertical mullions, recessed
dark metal spandrel band, and azure glazed curtain panel.
"""
import sand3d as s3d

W, H, T = 3000, 3000, 200
FRAME_W = 80
GLASS_MAT = ("glass", "#24a0ed")
ALU_MAT = ("aluminium", "#cfd6df")
SPANDREL_MAT = ("painted_metal", "#232d3b")

PIECE_META = {"no_collider": ["spandrel"]}


def build():
    glass_panel = s3d.material(
        s3d.at(s3d.box("glass_panel", W - 2 * FRAME_W, 120, H - 2 * FRAME_W),
               y=40, z=FRAME_W),
        *GLASS_MAT, opacity=0.62, roughness=0.08,
    )

    mull_l = s3d.material(
        s3d.at(s3d.box("mullions_alu", FRAME_W, T, H), x=-(W / 2 - FRAME_W / 2)),
        *ALU_MAT,
    )
    mull_r = s3d.material(
        s3d.at(s3d.box("mull_r", FRAME_W, T, H), x=+(W / 2 - FRAME_W / 2)),
        *ALU_MAT,
    )
    mull_bot = s3d.material(
        s3d.box("mull_bot", W - 2 * FRAME_W + 4, T, FRAME_W),
        *ALU_MAT,
    )
    mull_top = s3d.material(
        s3d.at(s3d.box("mull_top", W - 2 * FRAME_W + 4, T, FRAME_W), z=H - FRAME_W),
        *ALU_MAT,
    )
    mull_c_l = s3d.material(
        s3d.at(s3d.box("mull_c_l", 60, 180, H - 2 * FRAME_W + 4),
               x=-500, y=-10, z=FRAME_W - 2),
        *ALU_MAT,
    )
    mull_c_r = s3d.material(
        s3d.at(s3d.box("mull_c_r", 60, 180, H - 2 * FRAME_W + 4),
               x=+500, y=-10, z=FRAME_W - 2),
        *ALU_MAT,
    )
    mullions_alu = s3d.join(mull_l, mull_r, mull_bot, mull_top, mull_c_l, mull_c_r)

    spandrel = s3d.material(
        s3d.at(s3d.box("spandrel", W - 2 * FRAME_W - 4, 140, 516),
               y=20, z=FRAME_W + 2),
        *SPANDREL_MAT,
    )

    return s3d.assembly("wall_curtain_azure", glass_panel, mullions_alu, spandrel)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_curtain_azure_3x3.glb")
