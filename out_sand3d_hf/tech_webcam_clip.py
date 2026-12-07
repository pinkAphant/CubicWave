"""Chunky pill-shaped desktop streaming webcam seated on weighted clip foot."""
import sand3d as s3d

RUBBER = ("rubber", "#26292E")
PLASTIC = ("plastic", "#2E323A")
STEEL = ("brushed_steel", "#C4C9CF")
GLASS = ("glass", "#1A2430")
LED = ("light", "#32E06B")


def build():
    # Folded weighted rubber clip foot at z=0
    clip_base = s3d.at(
        s3d.material(s3d.box("clip_base", 64, 68, 14), *RUBBER),
        z=0,
    )
    clip_neck = s3d.at(
        s3d.material(s3d.box("clip_neck", 28, 24, 24), *RUBBER),
        z=14,
    )

    # Pill-shaped dark plastic capsule head (96 x 40 x 44 -> top at z=76)
    head = s3d.at(
        s3d.material(s3d.box("webcam_head", 96, 40, 44), *PLASTIC),
        y=-4,
        z=32,
    )

    # Brushed-steel lens ring + convex dark glass eye on -Y front
    with s3d.facets(10):
        lens_ring = s3d.at(
            s3d.material(s3d.cylinder("lens_ring", 34, 12), *STEEL),
            y=-18,
            z=54,
            rx=90,
        )
    with s3d.facets(8):
        lens_eye = s3d.at(
            s3d.material(s3d.cylinder("lens_eye", 22, 12), *GLASS),
            y=-22,
            z=54,
            rx=90,
        )

    # Tiny glowing green active LED
    led = s3d.at(
        s3d.material(s3d.box("active_led", 10, 10, 10), *LED),
        x=28,
        y=-22,
        z=50,
    )

    return s3d.assembly(
        "tech_webcam_clip",
        clip_base,
        clip_neck,
        head,
        lens_ring,
        lens_eye,
        led,
    )
