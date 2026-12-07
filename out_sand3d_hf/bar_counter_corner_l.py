"""Mitered 90-degree L-corner tavern bar counter module with leather armrest and brass footrail."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3822")
LEATHER = ("leather", "#6E2226")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    # L-shaped walnut counter body (1200 x 1200 x 1040)
    # Arm 1 along X (-600..+600, y=+40..+560), Arm 2 along Y (x=-560..-40, y=-600..+560)
    arm_x = s3d.at(
        s3d.material(s3d.box("bar_l_body_x", 1160, 520, 1040), *WALNUT),
        y=300,
        z=0,
    )
    arm_y = s3d.at(
        s3d.material(s3d.box("bar_l_body_y", 520, 640, 1040), *WALNUT),
        x=-320,
        y=-280,
        z=0,
    )
    parts.extend([arm_x, arm_y])

    # Walnut bar top (z=1040..1080)
    top_x = s3d.at(
        s3d.material(s3d.box("bar_l_top_x", 1200, 580, 40), *WALNUT),
        y=310,
        z=1040,
    )
    top_y = s3d.at(
        s3d.material(s3d.box("bar_l_top_y", 580, 620, 40), *WALNUT),
        x=-310,
        y=-290,
        z=1040,
    )
    parts.extend([top_x, top_y])

    # Mitered dark-red leather padded armrest rim at z=1080..1100 (seated atop bar top)
    armrest_x = s3d.at(
        s3d.material(s3d.box("bar_armrest_x", 1200, 60, 20), *LEATHER),
        y=50,
        z=1080,
    )
    armrest_y = s3d.at(
        s3d.material(s3d.box("bar_armrest_y", 60, 620, 20), *LEATHER),
        x=-50,
        y=-290,
        z=1080,
    )
    parts.extend([armrest_x, armrest_y])

    # 90-degree mitered brass tubular footrail at z=190
    with s3d.facets(8):
        rail_x = s3d.at(
            s3d.material(s3d.cylinder("bar_footrail_x", 38, 1120), *BRASS),
            x=-560,
            y=-20,
            z=190,
            ry=90,
        )
        rail_y = s3d.at(
            s3d.material(s3d.cylinder("bar_footrail_y", 38, 600), *BRASS),
            x=20,
            y=0,
            z=190,
            rx=90,
        )
        parts.extend([rail_x, rail_y])

    # Brass footrail brackets connecting to bar body
    for bx, by, bw, bd in [(-460, 20, 24, 60), (460, 20, 24, 60), (-30, -460, 60, 24)]:
        bracket = s3d.at(
            s3d.material(s3d.box(f"footrail_bracket_{bx}_{by}", bw, bd, 24), *BRASS),
            x=bx,
            y=by,
            z=178,
        )
        parts.append(bracket)

    return s3d.assembly("bar_counter_corner_l", *parts)
