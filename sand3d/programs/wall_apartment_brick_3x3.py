"""wall_apartment_brick_3x3 — warm brick walk-up wall (3000 x 200 x 3000 mm).

Two honest 800 x 1200 mm window openings at sill Z = 900, cut clear through
Y in [-100, +100]. Flush 60 mm stone sills fill the bottom of each cut,
keeping the module envelope exact and the exterior face at Y = -100.
"""
import sand3d as s3d

W, T, H = 3000, 200, 3000
WIN_W, WIN_H, SILL_Z = 800, 1200, 900
SILL_H = 60
WIN_X = (-750, 750)

BRICK = ("concrete", "#A85642")
STONE = ("concrete", "#D8C5A5")


def build():
    wall = s3d.material(s3d.box("apartment_wall", W, T, H), *BRICK)
    cuts = [
        s3d.at(
            s3d.box("window_cut", WIN_W, T + 80, WIN_H + SILL_H),
            x=cx,
            z=SILL_Z - SILL_H,
        )
        for cx in WIN_X
    ]
    wall = s3d.cut(wall, *cuts)

    sills = [
        s3d.material(
            s3d.at(s3d.box("window_sill", WIN_W, T, SILL_H), x=cx, z=SILL_Z - SILL_H),
            *STONE,
        )
        for cx in WIN_X
    ]
    window_sills = s3d.join(sills[0], *sills[1:])
    return s3d.assembly("wall_apartment_brick_3x3", wall, window_sills)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_apartment_brick_3x3.glb")
