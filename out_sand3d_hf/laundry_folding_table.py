"""Heavy laundromat island clothes-folding table seated at z=0."""
import sand3d as s3d

METAL = ("painted_metal", "#4B525A")
BIRCH = ("birch", "#DCC094")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    # 4 tubular steel legs (z=0..810)
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"table_leg_{sx}_{sy}", 50, 50, 810), *METAL),
                x=sx * 820,
                y=sy * 340,
                z=0,
            )
            parts.append(leg)

    # End crossbars and lower basket-storage rail bars at z=200
    for sx in (-1, 1):
        end_bar = s3d.at(
            s3d.material(s3d.box(f"end_crossbar_{sx}", 46, 630, 40), *METAL),
            x=sx * 820,
            z=200,
        )
        parts.append(end_bar)

    for sy in (-1, 1):
        low_rail = s3d.at(
            s3d.material(s3d.box(f"basket_rail_{sy}", 1604, 40, 40), *METAL),
            y=sy * 180,
            z=200,
        )
        apron = s3d.at(
            s3d.material(s3d.box(f"apron_rail_{sy}", 1590, 40, 50), *METAL),
            y=sy * 340,
            z=760,
        )
        parts.extend([low_rail, apron])

    # Chamfered birch laminate folding top (z=810..860)
    top = s3d.at(
        s3d.material(s3d.box("folding_top", 1776, 796, 50), *BIRCH),
        z=810,
    )
    parts.append(top)

    # Dark rubber impact bumper rim (1800 x 820 overall, offset in Z to avoid coplanar top)
    rim_f = s3d.at(
        s3d.material(s3d.box("bumper_rim_f", 1800, 14, 42), *RUBBER),
        y=-403,
        z=814,
    )
    rim_b = s3d.at(
        s3d.material(s3d.box("bumper_rim_b", 1800, 14, 42), *RUBBER),
        y=403,
        z=814,
    )
    rim_l = s3d.at(
        s3d.material(s3d.box("bumper_rim_l", 14, 792, 42), *RUBBER),
        x=-893,
        z=814,
    )
    rim_r = s3d.at(
        s3d.material(s3d.box("bumper_rim_r", 14, 792, 42), *RUBBER),
        x=893,
        z=814,
    )
    parts.extend([rim_f, rim_b, rim_l, rim_r])

    return s3d.assembly("laundry_folding_table", *parts)
