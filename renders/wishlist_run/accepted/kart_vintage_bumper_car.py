"""Carnival electric bumper car with wraparound rubber bumper and rear pole."""
import sand3d as s3d

BODY = ("painted_metal", "#2E84B8")
RUBBER = ("rubber", "#202226")
CHROME = ("chrome", "#CFD6DC")
SEAT = ("leather", "#382A22")

WHEEL_D = 260
WHEEL_W = 90


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"tire_{sx}_{sy}", WHEEL_D, WHEEL_W), *RUBBER),
                    x=sx * 420 - WHEEL_W // 2,
                    y=sy * 520,
                    z=130,
                    ry=90,
                )
                parts.append(wheel)

    # Low chassis floor connecting all four wheels
    chassis = s3d.at(s3d.material(s3d.box("chassis_floor", 860, 1240, 40), *BODY), z=120)
    parts.append(chassis)

    # Heavy wraparound rubber bumper ring
    bumper_outer = s3d.at(s3d.box("bumper_outer", 1280, 1920, 120), z=160)
    bumper_inner = s3d.at(s3d.box("bumper_inner", 1160, 1800, 140), z=150)
    bumper = s3d.material(s3d.cut(bumper_outer, bumper_inner), *RUBBER)
    parts.append(bumper)

    # Domed body tub
    tub_outer = s3d.at(s3d.box("body_tub_outer", 920, 1320, 480), z=160)
    tub_cut = s3d.at(s3d.box("body_tub_cut", 800, 1180, 420), z=240)
    tub = s3d.material(s3d.cut(tub_outer, tub_cut), *BODY)
    parts.append(tub)

    # Chrome front grille
    grille = s3d.at(s3d.material(s3d.box("chrome_grille", 560, 30, 220), *CHROME), y=-670, z=240)
    parts.append(grille)

    # Leather seat
    seat = s3d.at(s3d.material(s3d.box("driver_seat", 480, 420, 120), *SEAT), y=180, z=240)
    backrest = s3d.at(s3d.material(s3d.box("seat_backrest", 480, 100, 380), *SEAT), y=380, z=360)
    parts.extend([seat, backrest])

    # Steering column and wheel
    with s3d.facets(8):
        col = s3d.at(s3d.material(s3d.cylinder("steering_column", 40, 320), *CHROME), y=-320, z=240)
        sw = s3d.at(s3d.material(s3d.torus("steering_wheel", 220, 30), *RUBBER), y=-320, z=560)
        parts.extend([col, sw])

    # Tall rear spring pole
    with s3d.facets(12):
        pole = s3d.at(s3d.material(s3d.cylinder("rear_pole", 36, 820), *CHROME), x=280, y=520, z=160)
        cap = s3d.at(s3d.material(s3d.sphere("pole_cap", 80), *RUBBER), x=280, y=520, z=980)
        parts.extend([pole, cap])

    return s3d.assembly("kart_vintage_bumper_car", *parts)
