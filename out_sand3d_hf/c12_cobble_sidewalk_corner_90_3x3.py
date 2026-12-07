"""c12_cobble_sidewalk_corner_90_3x3 — 3000x3000x150 mm 90-degree outside cobble sidewalk corner.

Seated at z=0: a faceted rounded 500 mm wide granite `rock` (#928e86) curb wraps the
(+X,+Y) corner, terracotta `ceramic` (#9e5441) and warm grey `rock` (#7b7770) paver flags
pave the deck, and a recessed safety-yellow `plastic` (#e5ba24) tactile warning pad with
raised studs sits at the corner approach.
"""
import math

import sand3d as s3d

W, L, H = 3000, 3000, 150
BED = ("rock", "#6f6b64")
CURB = ("rock", "#928e86")
PAVER_A = ("ceramic", "#9e5441")
PAVER_B = ("rock", "#7b7770")
TACTILE = ("plastic", "#e5ba24")

COLS_X = (-1260, -760, -260, 240, 740)
ROWS_Y = (-1250, -750, -250, 250, 750)


def build():
    parts = [s3d.material(s3d.at(s3d.box("corner_bed", 2500, 2500, 130), x=-250, y=-250, z=0), *BED)]

    # granite curb wrapping the (+X,+Y) corner: two straight runs + faceted quarter arc
    curb_x = s3d.at(s3d.box("curb_run_x", 500, 2500, 150), x=1250, y=-250, z=0)
    parts.append(s3d.material(s3d.chamfer(curb_x, 15), *CURB))
    curb_y = s3d.at(s3d.box("curb_run_y", 2500, 500, 150), x=-250, y=1250, z=0)
    parts.append(s3d.material(s3d.chamfer(curb_y, 15), *CURB))
    arc_pts = [(1000, 1000)] + [
        (1000 + 500 * math.cos(math.radians(t)), 1000 + 500 * math.sin(math.radians(t)))
        for t in range(0, 91, 15)
    ]
    parts.append(s3d.material(
        s3d.at(s3d.extrude("curb_arc", s3d.poly(arc_pts), 150), z=0), *CURB))

    # paver flags (skipping the tactile pad footprint)
    for i, xc in enumerate(COLS_X):
        for k, yc in enumerate(ROWS_Y):
            if 0 <= xc <= 1000 and 0 <= yc <= 1000:
                continue
            parts.append(s3d.material(
                s3d.at(s3d.box(f"flag_{i}_{k}", 480, 480, 20), x=xc, y=yc, z=130),
                *(PAVER_A if (i + k) % 2 == 0 else PAVER_B)))

    # recessed tactile warning pad with raised studs
    parts.append(s3d.material(
        s3d.at(s3d.box("tactile_pad", 900, 600, 12), x=550, y=400, z=130), *TACTILE))
    with s3d.facets(8):
        for a in range(3):
            for b in range(5):
                parts.append(s3d.material(
                    s3d.at(s3d.cylinder(f"tactile_stud_{a}_{b}", 40, 8),
                           x=250 + a * 300, y=160 + b * 120, z=142), *TACTILE))
    return s3d.assembly("c12_cobble_sidewalk_corner_90_3x3", *parts)
