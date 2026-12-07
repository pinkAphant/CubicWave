"""c12_cobble_sidewalk_driveway_3x6 — 3000x6000x150 mm cobble sidewalk with dropped driveway apron.

Seated at z=0, curb facing +X: the 150 mm heritage `rock` (#7b7770) sidewalk is interrupted by
a 3200 mm wide depressed `concrete` (#94938d) vehicle crossover tapering from z=150 mm at the
back edge down to the z=100 mm gutter lip, flanked by tapered granite `rock` (#928e86) cheek curbs.
"""
import sand3d as s3d

W, L, H = 3000, 6000, 150
BED = ("rock", "#7b7770")
CURB = ("rock", "#928e86")
APRON = ("concrete", "#94938d")

COLS_X = (-1260, -760, -260, 240, 740)
SLOPE = [(-1500, 0), (1500, 0), (1500, 100), (-1500, 150)]


def sloped_slab(name, length, y, mat):
    ob = s3d.extrude(name, s3d.poly(SLOPE), length)
    ob = s3d.at(ob, rx=90, y=y + length / 2, z=0)   # at() places the frame origin
    return s3d.material(ob, *mat)


def build():
    parts = []
    for tag, yc, rows in (("n", 2300, (1935, 2665)), ("s", -2300, (-2665, -1935))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"walk_bed_{tag}", 2500, 1400, 130), x=-250, y=yc, z=0), *BED))
        for i, xc in enumerate(COLS_X):
            for k, yc2 in enumerate(rows):
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"flag_{tag}_{i}_{k}", 480, 650, 20), x=xc, y=yc2, z=130),
                    *(("rock", "#7b7770") if (i + k) % 2 == 0 else ("rock", "#716d66"))))
        curb = s3d.at(s3d.box(f"curb_{tag}", 500, 1400, 150), x=1250, y=yc, z=0)
        parts.append(s3d.material(s3d.chamfer(curb, 15), *CURB))

    # depressed vehicle crossover (2200 mm) + tapered granite cheek curbs (500 mm each)
    parts.append(sloped_slab("driveway_apron", 2200, 0, APRON))
    parts.append(sloped_slab("cheek_curb_n", 500, 1350, CURB))
    parts.append(sloped_slab("cheek_curb_s", 500, -1350, CURB))
    return s3d.assembly("c12_cobble_sidewalk_driveway_3x6", *parts)
