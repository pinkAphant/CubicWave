"""Loaded warehouse shipping pallet stacked with 8 staggered freight cartons."""
import sand3d as s3d

PINE = ("pine", "#C2965E")
BOX_A = ("pine", "#B88E5A")
BOX_B = ("pine", "#A67E4C")
STRAP = ("plastic", "#22252A")
CORNER = ("plastic", "#F0EFEA")

PW = 1200
PD = 1000


def build():
    parts = []

    for sx in (-1, 0, 1):
        for sy in (-1, 0, 1):
            block = s3d.at(
                s3d.material(s3d.box(f"pallet_block_{sx}_{sy}", 140, 120, 102), *PINE),
                x=sx * (PW // 2 - 70),
                y=sy * (PD // 2 - 60),
                z=24,
            )
            parts.append(block)

    for sy in (-1, 0, 1):
        bottom_board = s3d.at(
            s3d.material(s3d.box(f"bottom_board_{sy}", PW, 120, 26), *PINE),
            x=0,
            y=sy * (PD // 2 - 60),
            z=0,
        )
        parts.append(bottom_board)

    for i, dy in enumerate((-440, -220, 0, 220, 440)):
        top_slat = s3d.at(
            s3d.material(s3d.box(f"top_slat_{i}", PW, 120, 26), *PINE),
            x=0,
            y=dy,
            z=124,
        )
        parts.append(top_slat)

    for i, (bx, by, bw, bd, bh, mat) in enumerate(
        (
            (-295, -245, 580, 480, 550, BOX_A),
            (295, -245, 580, 480, 550, BOX_B),
            (-295, 245, 580, 480, 550, BOX_B),
            (295, 245, 580, 480, 550, BOX_A),
        )
    ):
        box = s3d.at(s3d.material(s3d.box(f"carton_low_{i}", bw, bd, bh), *mat), x=bx, y=by, z=148)
        parts.append(box)

    for i, (bx, by, bw, bd, bh, mat) in enumerate(
        (
            (-245, -245, 680, 480, 540, BOX_B),
            (345, -245, 480, 480, 540, BOX_A),
            (-345, 245, 480, 480, 540, BOX_A),
            (245, 245, 680, 480, 540, BOX_B),
        )
    ):
        box = s3d.at(s3d.material(s3d.box(f"carton_top_{i}", bw, bd, bh), *mat), x=bx, y=by, z=696)
        parts.append(box)

    for sx in (-320, 320):
        strap_top = s3d.at(
            s3d.material(s3d.box(f"strap_top_{sx}", 18, 986, 10), *STRAP),
            x=sx,
            y=0,
            z=1230,
        )
        parts.append(strap_top)
        for sy in (-1, 1):
            strap_side = s3d.at(
                s3d.material(s3d.box(f"strap_side_{sx}_{sy}", 18, 10, 1090), *STRAP),
                x=sx,
                y=sy * 488,
                z=146,
            )
            parts.append(strap_side)

    for sx in (-1, 1):
        for sy in (-1, 1):
            corner = s3d.at(
                s3d.material(s3d.box(f"corner_guard_{sx}_{sy}", 34, 34, 1080), *CORNER),
                x=sx * 576,
                y=sy * 476,
                z=152,
            )
            parts.append(corner)

    return s3d.assembly("ind_pallet_loaded_boxes", *parts)
