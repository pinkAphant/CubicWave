"""c12_cobble_sidewalk_3x6 — 3000x6000x150 mm heritage paved sidewalk run, seated at z=0.

Street runs along Y with the curb facing +X: a 500 mm wide chamfered granite `rock`
(#928e86) curb band scored into 1000 mm blocks flanks a 2500 mm wide staggered paver
deck of terracotta `ceramic` (#9e5441) and warm grey `rock` (#7c7870) flags over a
full-footprint bedding slab.
"""
import sand3d as s3d

W, L, H = 3000, 6000, 150
BED = ("rock", "#64615c")
CURB = ("rock", "#928e86")
PAVER_A = ("ceramic", "#9e5441")
PAVER_B = ("rock", "#7c7870")

COLS_X = (-1260, -760, -260, 240, 740)                   # 5 cols x 480
ROWS_Y = (-2625, -1875, -1125, -375, 375, 1125, 1875, 2625)   # 8 rows x 730


def build():
    parts = [s3d.material(s3d.at(s3d.box("walk_bed", 2500, L, 130), x=-250, z=0), *BED)]
    for k in range(6):
        curb = s3d.at(s3d.box(f"curb_block_{k}", 500, 990, 150), x=1250, y=-2500 + k * 1000, z=0)
        parts.append(s3d.material(s3d.chamfer(curb, 15), *CURB))
    for i, xc in enumerate(COLS_X):
        for k, yc in enumerate(ROWS_Y):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"paver_{i}_{k}", 480, 730, 20), x=xc, y=yc, z=130),
                *(PAVER_A if (i + k) % 2 == 0 else PAVER_B)))
    return s3d.assembly("c12_cobble_sidewalk_3x6", *parts)
