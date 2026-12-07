"""Dreamcast tower civic red-brick wall: limestone plinth/coping, header bands, quoins.

3000 x 220 x 3000 wall module (Y in [-120, +100], Y_max = +100 interior flush).
Terracotta brick core framed between limestone plinth and coping with alternating
proud brick quoins at the corners and horizontal header relief bands.
"""
import sand3d as s3d

W, H = 3000, 3000
PLINTH_H, COPING_H = 320, 180
BRICK_MAT = ("concrete", "#a84438")
RELIEF_MAT = ("concrete", "#91382e")
STONE_MAT = ("concrete", "#d8d2c5")

PIECE_META = {"no_collider": ["brick_relief"]}


def build():
    brick_core = s3d.material(
        s3d.at(s3d.box("brick_core", W, 194, H - PLINTH_H - COPING_H),
               y=3, z=PLINTH_H),
        *BRICK_MAT,
    )
    plinth = s3d.material(
        s3d.at(s3d.box("plinth", W, 220, PLINTH_H), y=-10, z=0),
        *STONE_MAT,
    )
    coping = s3d.material(
        s3d.at(s3d.box("coping", W, 220, COPING_H), y=-10, z=H - COPING_H),
        *STONE_MAT,
    )

    reliefs = []
    for i, bz in enumerate((560, 1040, 1520, 2000, 2480)):
        name = "brick_relief" if i == 0 else f"band_{i}"
        band = s3d.material(
            s3d.at(s3d.box(name, W, 14, 60), y=-101, z=bz),
            *RELIEF_MAT,
        )
        reliefs.append(band)

    for i in range(10):
        qw = 340 if i % 2 == 0 else 220
        qz = 400 + i * 240
        for side in (-1, 1):
            quoin = s3d.material(
                s3d.at(s3d.box(f"quoin_{i}_{side}", qw, 20, 140),
                       x=side * (W / 2 - qw / 2), y=-104, z=qz),
                *RELIEF_MAT,
            )
            reliefs.append(quoin)

    brick_relief = s3d.join(reliefs[0], *reliefs[1:])

    return s3d.assembly("wall_civic_brick_red", brick_core, plinth, coping,
                        brick_relief)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_civic_brick_red_3x3.glb")
