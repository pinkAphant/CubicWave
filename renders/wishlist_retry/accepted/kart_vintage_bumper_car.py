"""Carnival electric bumper car with wraparound rubber bumper and rear pole."""
import sand3d as s3d

BODY = ("painted_metal", "#2E84B8")
RUBBER = ("rubber", "#202226")
CHROME = ("chrome", "#CFD6DC")
SEAT = ("leather", "#3A2A22")

WHEEL_D = 280
WHEEL_W = 90


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"tire_{sx}_{sy}", WHEEL_D, WHEEL_W), *RUBBER),
                    x=sx * 440,
                    y=sy * 420,
                    z=140,
                    ry=90,
                )
                parts.append(wheel)

        # Heavy wraparound rubber bumper ring
        bumper = s3d.at(
            s3d.material(s3d.tube("wraparound_bumper", 1280, 1100, 140), *RUBBER),
            z=220,
        )
        parts.append(bumper)

        # Painted metal domed body ring
        body = s3d.at(
            s3d.material(s3d.cylinder("bumper_body", 1060, 420), *BODY),
            z=240,
        )
        dome = s3d.at(
            s3d.material(s3d.dome("body_dome", 1060, 220), *BODY),
            z=660,
        )
        parts.extend([body, dome])

        # Chrome grille
        grille = s3d.at(
            s3d.material(s3d.box("chrome_grille", 420, 60, 160), *CHROME),
            y=-520,
            z=360,
        )
        parts.append(grille)

        # Seat backrest
        seat = s3d.at(
            s3d.material(s3d.box("seat_back", 460, 120, 340), *SEAT),
            y=220,
            z=620,
        )
        parts.append(seat)

        # Tall rear spring pole
        pole = s3d.at(
            s3d.material(s3d.cylinder("rear_pole", 36, 1080), *CHROME),
            x=0,
            y=420,
            z=0,
        )
        parts.append(pole)

    return s3d.assembly("kart_vintage_bumper_car", *parts)
