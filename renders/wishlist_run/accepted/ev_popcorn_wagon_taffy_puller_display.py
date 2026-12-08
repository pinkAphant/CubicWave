"""Stylized low-poly popcorn wagon with glass-enclosed mechanical twin-arm taffy-puller cabinet."""
import sand3d as s3d

WIDTH = 1550
DEPTH = 920
HEIGHT = 2100

TEAL = ("painted_metal", "#42A8A0")
STEEL = ("steel", "#C8D0D8")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#D8A84E")
RUBBER = ("rubber", "#22252A")
CHROME = ("chrome", "#D0D6DC")
GLOW = ("light", "#FFE28A")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_wheel_{sx}_{sy}", 340, 64), *RUBBER),
                    x=sx * 620,
                    y=sy * 420,
                    z=170,
                    rx=90,
                )
                hub = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_hub_{sx}_{sy}", 140, 76), *BRASS),
                    x=sx * 620,
                    y=sy * 420,
                    z=170,
                    rx=90,
                )
                parts.extend([wheel, hub])

    # Lower carnival cart body (1550 x 920 x 860)
    cart_body = s3d.at(s3d.material(s3d.box("carnival_cart_body", WIDTH, DEPTH, 860), *TEAL), z=0)
    parts.append(cart_body)

    # Twin brass taffy boiler kettles on counter
    counter = s3d.at(s3d.material(s3d.box("serving_counter", WIDTH - 40, DEPTH - 40, 40), *BRASS), z=860)
    parts.append(counter)
    with s3d.facets(12):
        for i, kx in enumerate((-420, -180)):
            kettle = s3d.at(
                s3d.material(s3d.cylinder(f"taffy_boiler_kettle_{i}", 180, 220), *BRASS),
                x=kx,
                y=-120,
                z=900,
            )
            parts.append(kettle)

    # Glass-enclosed mechanical twin-arm taffy-puller cabinet (z=900..2100)
    for cx in (-680, 680):
        for cy in (-360, 360):
            post = s3d.at(
                s3d.material(s3d.box(f"cabinet_post_{cx}_{cy}", 44, 44, 1160), *STEEL),
                x=cx,
                y=cy,
                z=900,
            )
            parts.append(post)

    cab_glass_front = s3d.at(
        s3d.material(s3d.box("taffy_cabinet_glass_front", 1320, 16, 1080), *GLASS),
        x=0,
        y=-360,
        z=940,
    )
    cab_glass_back = s3d.at(
        s3d.material(s3d.box("taffy_cabinet_glass_back", 1320, 16, 1080), *GLASS),
        x=0,
        y=360,
        z=940,
    )
    cab_roof = s3d.at(
        s3d.material(s3d.box("taffy_cabinet_roof", WIDTH - 40, DEPTH - 40, 44), *STEEL),
        z=2020,
    )
    parts.extend([cab_glass_front, cab_glass_back, cab_roof])

    # Mechanical twin-arm taffy puller inside cabinet
    with s3d.facets(12):
        for i, px in enumerate((220, 480)):
            puller_post = s3d.at(
                s3d.material(s3d.cylinder(f"taffy_puller_post_{i}", 48, 680), *CHROME),
                x=px,
                y=0,
                z=900,
            )
            puller_arm = s3d.at(
                s3d.material(s3d.box(f"taffy_puller_arm_{i}", 220, 32, 32), *BRASS),
                x=px,
                y=0,
                z=1520,
            )
            parts.extend([puller_post, puller_arm])

    # Glowing marquee sign on top
    marquee = s3d.at(
        s3d.material(s3d.box("taffy_marquee_sign", 960, 120, 180), *GLOW),
        z=1920,
    )
    parts.append(marquee)

    return s3d.assembly("ev_popcorn_wagon_taffy_puller_display", *parts)
