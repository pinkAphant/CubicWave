"""Chunky upright 12-inch vinyl LP record in sleeve."""
import sand3d as s3d

CREAM = ("plastic", "#F0E8D8")
CORAL = ("plastic", "#DE5842")
VINYL = ("glossy_plastic", "#1C1E22")
LABEL = ("plastic", "#F2C944")


def build():
    # 10 mm thick square graphic album jacket (316 x 10 x 316) at y=-1 (y=-6..+4)
    jacket = s3d.at(
        s3d.material(s3d.box("album_jacket", 316, 10, 316), *CREAM),
        x=-20,
        y=-1,
        z=0,
    )

    # Geometric diagonal cover stripe proud on -Y front (y=-10..0)
    stripe = s3d.at(
        s3d.material(s3d.box("cover_stripe", 160, 10, 44), *CORAL),
        x=-20,
        y=-5,
        z=136,
        ry=35,
    )

    # 10 mm thick black 16-gon vinyl disc peeking 40 mm out +X edge (y=-2..+8)
    with s3d.facets(16):
        disc = s3d.at(
            s3d.material(s3d.cylinder("vinyl_disc", 300, 10), *VINYL),
            x=28,
            y=8,
            z=158,
            rx=90,
        )

    # Yellow center label proud on +Y face (y=0..+10 -> total Y = 20 mm)
    with s3d.facets(8):
        label = s3d.at(
            s3d.material(s3d.cylinder("center_label", 96, 10), *LABEL),
            x=28,
            y=10,
            z=158,
            rx=90,
        )

    return s3d.assembly("tech_vinyl_record_sleeve", jacket, stripe, disc, label)
