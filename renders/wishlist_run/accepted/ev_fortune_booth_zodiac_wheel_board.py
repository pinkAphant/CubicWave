"""Stylized low-poly fortune booth with a 12-segment zodiac wheel."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3A22")
NAVY = ("painted_metal", "#202C48")
BRASS = ("brass", "#D8AE42")
CREAM = ("painted_metal", "#F2E8CF")


def build():
    parts = []
    # Standing walnut easel frame (1200 x 480 x 1950)
    for side, sx in [("left", -560), ("right", 560)]:
        leg = s3d.at(
            s3d.material(s3d.box(f"easel_leg_{side}", 60, 60, 1950), *WALNUT),
            x=sx,
            y=180,
            z=0,
        )
        parts.append(leg)
    crossbar = s3d.at(
        s3d.material(s3d.box("easel_crossbar", 1180, 60, 60), *WALNUT),
        x=0,
        y=180,
        z=1890,
    )
    parts.append(crossbar)

    # Rotating 12-segment zodiac wheel (1000 mm dia)
    with s3d.facets(12):
        wheel = s3d.at(
            s3d.material(s3d.cylinder("zodiac_wheel", 1000, 40), *NAVY),
            x=0,
            y=150,
            z=1050,
            rx=90,
        )
        hub = s3d.at(
            s3d.material(s3d.cylinder("wheel_hub", 180, 60), *BRASS),
            x=0,
            y=110,
            z=1050,
            rx=90,
        )
        parts.extend([wheel, hub])

    # 12 brass zodiac markers around the wheel rim
    for i in range(12):
        import math
        ang = i * (2 * math.pi / 12)
        mx = round(420 * math.cos(ang))
        mz = 1050 + round(420 * math.sin(ang))
        marker = s3d.at(
            s3d.material(s3d.box(f"zodiac_marker_{i}", 40, 20, 40), *BRASS),
            x=mx,
            y=100,
            z=mz - 20,
        )
        parts.append(marker)

    # Brass pointer at top
    pointer = s3d.at(
        s3d.material(s3d.wedge("wheel_pointer", 80, 40, 140), *BRASS),
        x=0,
        y=90,
        z=1550,
    )
    parts.append(pointer)

    return s3d.assembly("ev_fortune_booth_zodiac_wheel_board", *parts)
