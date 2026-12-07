"""c12_cobble_sidewalk_curb_ramp_3x6 — 3000x6000x150 mm accessible cobble sidewalk curb-cut ramp.

Seated at z=0, curb facing +X: a 150 mm tall `rock` (#7b7770) paved walkway with a centered
1500 mm wide flush sloped `concrete` (#a2a09a) pedestrian ramp descending from z=150 mm to the
z=100 mm road datum between tapered granite `rock` (#928e86) flare wings, with a yellow
`plastic` (#e5ba24) tactile strip at the ramp head.
"""
import sand3d as s3d

W, L, H = 3000, 6000, 150
BED = ("rock", "#7b7770")
CURB = ("rock", "#928e86")
RAMP = ("concrete", "#a2a09a")
TACTILE = ("plastic", "#e5ba24")

COLS_X = (-1260, -760, -260, 240, 740)
ROWS = ((1600, (1935, 2665)), (-1600, (-2665, -1935)))   # walkway sections y |1500..3000|


def sloped_slab(name, xz_pts, length, y, mat):
    ob = s3d.extrude(name, s3d.poly(xz_pts), length)
    ob = s3d.at(ob, rx=90, y=y + length / 2, z=0)   # at() places the frame origin
    return s3d.material(ob, *mat)


def build():
    parts = []
    for tag, yc, rows in (("n", 2250, ROWS[0][1]), ("s", -2250, ROWS[1][1])):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"walk_bed_{tag}", 2500, 1500, 130), x=-250, y=yc, z=0), *BED))
        for i, xc in enumerate(COLS_X):
            for k, yc2 in enumerate(rows):
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"flag_{tag}_{i}_{k}", 480, 650, 20), x=xc, y=yc2, z=130),
                    *(("rock", "#7b7770") if (i + k) % 2 == 0 else ("rock", "#716d66"))))
        curb = s3d.at(s3d.box(f"curb_{tag}", 500, 1500, 150), x=1250, y=yc, z=0)
        parts.append(s3d.material(s3d.chamfer(curb, 15), *CURB))

    # centered 1500 mm sloped concrete ramp: flat head, then down to z=100 at the +X lip
    parts.append(sloped_slab(
        "curb_ramp", [(-1500, 0), (1500, 0), (1500, 100), (-900, 146), (-1500, 146)],
        1500, 0, RAMP))
    # tapered granite flare wings
    for tag, yc in (("n", 1125), ("s", -1125)):
        parts.append(sloped_slab(
            f"flare_wing_{tag}",
            [(-1500, 0), (1500, 0), (1500, 104), (-300, 150), (-1500, 150)],
            750, yc, CURB))
    # tactile strip at the ramp head (proud of the lowered 146 mm ramp head, flush at z=150)
    parts.append(s3d.material(
        s3d.at(s3d.box("tactile_strip", 280, 1480, 10), x=-1200, y=0, z=140), *TACTILE))
    return s3d.assembly("c12_cobble_sidewalk_curb_ramp_3x6", *parts)
