"""Tethered pipe-inspection crawler robot with LED ring camera and umbilical gland."""
import sand3d as s3d

STEEL = ("brushed_steel", "#969CA2")
RUBBER = ("rubber", "#22252A")
LIGHT = ("light", "#FFF4CC")
BRASS = ("brass", "#C49A42")

W, D, H = 340, 520, 280


def build():
    parts = []
    # Four-wheel waterproof tube chassis (340 x 520 x 280)
    for sx in (-1, 1):
        for sy in (-1, 1):
            with s3d.facets(10):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"crawler_wheel_{sx}_{sy}", 110, 44), *RUBBER),
                    x=sx * 146,
                    y=sy * 150,
                    z=55,
                    ry=90,
                )
                parts.append(wheel)

    chassis = s3d.at(s3d.material(s3d.box("crawler_chassis", 260, 420, 110), *STEEL), z=55)
    parts.append(chassis)

    # Front LED ring camera (top at z=280)
    with s3d.facets(14):
        cam_ring = s3d.at(
            s3d.material(s3d.cylinder("led_camera_ring", 120, 115), *LIGHT),
            y=-160,
            z=165,
            rx=90,
        )
        parts.append(cam_ring)

    # Rear brass umbilical gland
    with s3d.facets(10):
        gland = s3d.at(
            s3d.material(s3d.cylinder("umbilical_gland", 56, 60), *BRASS),
            y=200,
            z=110,
            rx=90,
        )
        parts.append(gland)

    # Skid bumpers
    for sx in (-1, 1):
        skid = s3d.at(s3d.material(s3d.box(f"skid_bumper_{sx}", 24, 380, 24), *RUBBER), x=sx * 158, z=40)
        parts.append(skid)

    return s3d.assembly("robotics_sewer_crawler", *parts)
