"""Roadside stand of nine staggered vintage state license plates."""
import sand3d as s3d

OAK = ("oak", "#6E5438")
PLATE_BLUE = ("painted_metal", "#2E5896")
PLATE_YELLOW = ("painted_metal", "#E4B424")
PLATE_RED = ("painted_metal", "#C83428")

PLATE_MATS = [PLATE_BLUE, PLATE_YELLOW, PLATE_RED]


def build():
    parts = []
    # Oak mounting board seated at z=0
    board = s3d.at(
        s3d.material(s3d.box("oak_mounting_board", 920, 24, 840), *OAK),
        y=58,
        z=0,
    )
    parts.append(board)

    # 9 staggered stamped plates (3 cols x 3 rows)
    for row in range(3):
        rz = 120 + row * 260
        for col in range(3):
            cx = -290 + col * 290
            mat = PLATE_MATS[(row + col) % 3]
            plate = s3d.at(
                s3d.material(s3d.box(f"plate_{row}_{col}", 240, 12, 120), *mat),
                x=cx,
                y=40,
                z=rz,
            )
            parts.append(plate)

    return s3d.assembly("junkyard_license_plate_display", *parts)
