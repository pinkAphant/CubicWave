"""Stylized low-poly ring toss stall with a 15-bottle pyramid."""
import sand3d as s3d

PINE = ("pine", "#c29258")
GLASS = ("glass", "#48a868")
CREAM = ("painted_metal", "#f2ead8")
RED = ("painted_metal", "#d64545")
BRASS = ("brass", "#d8a84e")

WIDTH = 2400
DEPTH = 1500
HEIGHT = 2450


def build():
    parts = []
    # Open-front pine game stall frame seated at z=0
    for sx in (-1140, 1140):
        for sy in (-690, 690):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 80, 80, 2100), *PINE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 2200, 40, 1900), *PINE), y=690, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", WIDTH, DEPTH, 60), *PINE), z=920))
    parts.append(s3d.at(s3d.material(s3d.box("tossing_rail", 2200, 60, 60), *BRASS), y=-690, z=980))

    # Striped awning roof
    for i in range(6):
        mat = CREAM if i % 2 == 0 else RED
        parts.append(s3d.at(s3d.material(s3d.box(f"awning_stripe_{i}", 400, 1500, 40), *mat), x=-1000 + i * 400, z=2100))

    # Stepped rear table holding 15 glass milk bottles (5 + 4 + 3 + 2 + 1)
    with s3d.facets(12):
        for row, count in enumerate((5, 4, 3, 2, 1)):
            row_z = 980 + row * 120
            for col in range(count):
                bx = (col - (count - 1) / 2) * 220
                by = 420 - row * 40
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"bottle_{row}_{col}", 110, 220), *GLASS), x=bx, y=by, z=row_z))

    return s3d.assembly("ev_ring_toss_stall_bottle_pyramid", *parts)
