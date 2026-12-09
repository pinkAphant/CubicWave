"""Roadside stand of nine staggered vintage state license plates."""
import sand3d as s3d

OAK = ("oak", "#6E5438")
PLATE_BLUE = ("painted_metal", "#2E5896")
PLATE_YELLOW = ("painted_metal", "#E4B424")
PLATE_RED = ("painted_metal", "#C83428")

PLATE_MATS = [PLATE_BLUE, PLATE_YELLOW, PLATE_RED]


def build():
    parts = []
    # Oak backing board seated at z=0
    board = s3d.at(
        s3d.material(s3d.box("oak_backing_board", 920, 24, 840), *OAK),
        y=58,
        z=0,
    )
    parts.append(board)

    # 3x3 staggered grid of stamped license plates (240x120x12)
    for row in range(3):
        for col in range(3):
            idx = row * 3 + col
            mat = PLATE_MATS[idx % 3]
            px = -290 + col * 290
            py = 40 - (idx % 2) * 8
            pz = 120 + row * 260
            plate = s3d.at(
                s3d.material(s3d.box(f"license_plate_{idx}", 240, 12, 120), *mat),
                x=px,
                y=py,
                z=pz,
            )
            parts.append(plate)

    return s3d.assembly("junkyard_license_plate_display", *parts)
