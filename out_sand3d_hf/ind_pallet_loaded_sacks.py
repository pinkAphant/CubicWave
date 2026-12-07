"""Warehouse pallet stacked with 5 cross-stacked courses of bulk material sacks."""
import sand3d as s3d

PINE = ("pine", "#C2965E")
GREY_SACK = ("fabric", "#ABA89E")
TAN_SACK = ("fabric", "#C4B496")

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

    course_h = 164
    for c in range(5):
        cz = 148 + c * (course_h - 2)
        use_chamfer = c >= 2
        if c % 2 == 0:
            for ix, sx in enumerate((-1, 1)):
                for iy, sy in enumerate((-1, 1)):
                    mat = GREY_SACK if (ix + iy + c) % 2 == 0 else TAN_SACK
                    prim = s3d.box(f"sack_{c}_{ix}_{iy}", 560, 460, course_h)
                    if use_chamfer:
                        prim = s3d.chamfer(prim, 24)
                    sack = s3d.at(s3d.material(prim, *mat), x=sx * 285, y=sy * 235, z=cz)
                    parts.append(sack)
        else:
            for ix, sx in enumerate((-1, 0, 1)):
                mat = TAN_SACK if (ix + c) % 2 == 0 else GREY_SACK
                prim = s3d.box(f"sack_{c}_{ix}", 370, 920, course_h)
                if use_chamfer:
                    prim = s3d.chamfer(prim, 24)
                sack = s3d.at(s3d.material(prim, *mat), x=sx * 380, y=0, z=cz)
                parts.append(sack)

    return s3d.assembly("ind_pallet_loaded_sacks", *parts)
