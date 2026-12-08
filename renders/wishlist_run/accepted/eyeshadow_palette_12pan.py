"""eyeshadow_palette_12pan — 168x92x22 mm 12-pan makeup eyeshadow palette.

Matte plastic (#2C2A32) hinged case with inner mirror and 12 colorful ceramic
powder pans in a 4x3 grid, seated flush at z=0.
"""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 168, 92, 22
CASE_H = 12
LID_H = 10
WALL = 8

PLASTIC = ("plastic", "#2C2A32")
MIRROR = ("glass", "#DCE4EC")

PANS = [
    ("snow", "#F2E9DC"), ("blush", "#E8A9A0"), ("rose", "#C46A6E"),
    ("berry", "#8E3B5E"), ("plum", "#5E2A4E"), ("violet", "#7A5A9E"),
    ("copper", "#B0713E"), ("bronze", "#8E5A34"), ("gold", "#D9A84E"),
    ("olive", "#6E7A4E"), ("teal", "#3E7A7E"), ("slate", "#4E5A6E"),
]


def build():
    base = s3d.box("palette_base", WIDTH, DEPTH, CASE_H)
    base = s3d.cut(base, s3d.at(s3d.box("pan_cavity", WIDTH - 2 * WALL,
                                          DEPTH - 2 * WALL, CASE_H), z=WALL))
    base = s3d.material(base, *PLASTIC)

    lid = s3d.box("palette_lid", WIDTH, DEPTH, LID_H)
    lid = s3d.cut(lid, s3d.at(s3d.box("lid_cavity", WIDTH - 2 * WALL,
                                        DEPTH - 2 * WALL, LID_H), z=-1))
    lid = s3d.at(lid, z=CASE_H)
    lid = s3d.material(lid, *PLASTIC)

    mirror = s3d.at(s3d.material(s3d.box("inner_mirror", WIDTH - 2 * WALL - 8,
                                          DEPTH - 2 * WALL - 8, 2), *MIRROR),
                    z=CASE_H)

    pans = []
    for i, (name, hexcol) in enumerate(PANS):
        col, row = i % 4, i // 4
        x = -54 + col * 36
        y = -22 + row * 22
        pan = s3d.at(s3d.material(s3d.box(f"pan_{name}", 30, 18, 6),
                                  "ceramic", hexcol), x=x, y=y, z=WALL)
        pans.append(pan)

    lid_group = s3d.group("palette_lid_group", lid, mirror)
    s3d.joint("palette_lid_hinge", lid_group, on=s3d.bbox(base, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 100))

    return s3d.assembly("eyeshadow_palette_12pan", base, *pans, lid_group)
