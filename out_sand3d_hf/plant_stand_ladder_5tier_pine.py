"""plant_stand_ladder_5tier_pine — 5-tier A-frame slatted pine display ladder.

760x380x1480mm, front stepped toward -Y, floor z=0. Pine side columns
(pine #C59B65) rake inward in three stepped segments, holding five
graduating slatted shelves (depths 380..200, tops at z=140..1380).
"""
import sand3d as s3d

W, D, H = 760, 380, 1480
PINE = ("pine", "#C59B65")

RAIL_X = 368          # side columns at x=+/-368 -> 760mm overall
TOPS = (140, 450, 760, 1070, 1380)
SHELF_T = 24

# stepped A-frame segments: (z0, z1, |y| center, |x| center) — rake 176 -> 110
STEPS = ((0, 510, 176, 366), (490, 1010, 156, 362),
         (990, 1400, 133, 366), (1330, 1480, 110, 362))


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for k, (z0, z1, yc, xc) in enumerate(STEPS):
                parts.append(s3d.material(
                    s3d.at(s3d.box("rail_%d_%d_%d" % (sx, sy, k),
                                   28, 28, z1 - z0),
                           x=sx * xc, y=sy * yc, z=z0), *PINE))

    depths = (372, 335, 290, 245, 200)
    for i, top in enumerate(TOPS):
        parts.append(s3d.material(
            s3d.at(s3d.box("shelf_%d" % i, 752, depths[i], SHELF_T),
                   z=top - SHELF_T), *PINE))

    return s3d.assembly("plant_stand_ladder_5tier_pine", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_stand_ladder_5tier_pine.glb")
