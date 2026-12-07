"""C12 3000x220x3000 mm attached garage exterior sidewall seated at z=0.

Lower 500 mm poured `concrete` (#848683) curb stem, exterior horizontal `pine` (#d6d1c6)
lap siding bands, and interior unfinished exposed `pine` (#c99f68) vertical wall studs
spaced at 600 mm centers with mid-height fire-blocking.
"""
import sand3d as s3d

W, D, H = 3000, 220, 3000
CONCRETE_H = 500
SANDING_H = H - CONCRETE_H
STUD_C = 600
STUD_T = 100
FIRE_H = 1200
FIRE_W = 240
FIRE_X = -1000

CONCRETE_MAT = ("concrete", "#848683")
SANDING_MAT = ("pine", "#d6d1c6")
STUD_MAT = ("pine", "#c99f68")
FIRE_MAT = ("pine", "#b58c5a")


def _sanding_bands():
    """6 horizontal lap siding bands extruded across the 2720 mm siding bay."""
    pts = [(0, -90), (SANDING_H, -90), (SANDING_H, -100)]
    for i in range(5):
        pts.append((SANDING_H - round(i * (SANDING_H - 100) / 5), -116))
        if i < 4:
            pts.append((SANDING_H - round((i + 1) * (SANDING_H - 100) / 5), -100))
    pts.append((100, -100))
    span_w = W - 2 * 120
    boards = s3d.extrude("sanding_bands", s3d.poly(pts), span_w)
    boards = s3d.at(boards, x=span_w / 2, y=0, z=CONCRETE_H, ry=-90)
    return s3d.material(boards, *SANDING_MAT)


def build():
    curb_stem = s3d.material(
        s3d.at(s3d.box("curb_stem", W, D, CONCRETE_H), y=0, z=0),
        *CONCRETE_MAT,
    )
    studs = []
    for i in range(5):
        cx = -1350 + i * STUD_C
        stud = s3d.material(
            s3d.at(s3d.box("wall_stud", STUD_T, D, SANDING_H), x=cx, y=0, z=CONCRETE_H),
            *STUD_MAT,
        )
        studs.append(stud)
    wall_studs = s3d.join(studs[0], *studs[1:])
    fire_block = s3d.material(
        s3d.at(s3d.box("fire_block", FIRE_W, D, FIRE_H), x=FIRE_X, y=0, z=CONCRETE_H),
        *FIRE_MAT,
    )
    sanding_bands = _sanding_bands()
    return s3d.assembly(
        "c12_rambler_garage_side_wall_3x3",
        curb_stem, wall_studs, fire_block, sanding_bands,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_garage_side_wall_3x3.glb")
