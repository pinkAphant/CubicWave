"""Classic rolled-arm 3-seat Chesterfield sofa seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#3D2516")
LEATHER_DARK = ("leather", "#5E301F")
LEATHER_CUSH = ("leather", "#6B3824")
BRASS = ("brass", "#C99B3B")


def build():
    parts = []
    # Four turned dark walnut bun feet (d=80, h=90, facets(10))
    with s3d.facets(10):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"bun_foot_{sx}_{sy}", 80, 90), *WALNUT),
                        x=sx * 980,
                        y=sy * 360,
                        z=0,
                    )
                )

    # Deep box apron (2160 x 880 x 210 at z=90..300)
    apron = s3d.at(s3d.material(s3d.box("box_apron", 2160, 880, 210), *LEATHER_DARK), z=90)
    parts.append(apron)

    # Arm piers + rolled cylindrical scroll arms (d=240 along Y, z=540..780)
    for sx in (-1, 1):
        pier = s3d.at(
            s3d.material(s3d.box(f"arm_pier_{sx}", 230, 880, 260), *LEATHER_DARK),
            x=sx * 1000,
            z=300,
        )
        with s3d.facets(12):
            roll = s3d.at(
                s3d.material(s3d.cylinder(f"rolled_arm_{sx}", 240, 920), *LEATHER_DARK),
                x=sx * 1000,
                y=460,
                z=660,
                rx=90,
            )
        # Brass nailhead trim strip along arm front (seated into arm_pier)
        nailhead = s3d.at(
            s3d.material(s3d.box(f"nailhead_trim_{sx}", 16, 14, 190), *BRASS),
            x=sx * 1000,
            y=-438,
            z=550,
        )
        parts.extend([pier, roll, nailhead])

    # Equal-height rolled backrest (1760 x 220 x 480 at z=300..780) with tuft grid buttons
    backrest = s3d.at(
        s3d.material(s3d.box("rolled_backrest", 1760, 220, 480), *LEATHER_DARK),
        y=330,
        z=300,
    )
    parts.append(backrest)
    for ix in range(5):
        for iz in range(2):
            tuft = s3d.at(
                s3d.material(s3d.box(f"tuft_button_{ix}_{iz}", 22, 14, 22), *WALNUT),
                x=-640 + ix * 320,
                y=216,
                z=540 + iz * 130,
            )
            parts.append(tuft)

    # Three thick chamfered leather seat cushions (580 x 640 x 150 at z=300..450)
    for i, cx in enumerate((-590, 0, 590)):
        cush = s3d.at(
            s3d.material(s3d.box(f"seat_cushion_{i}", 580, 640, 150), *LEATHER_CUSH),
            x=cx,
            y=-100,
            z=300,
        )
        parts.append(cush)

    return s3d.assembly("sofa_3seat_leather_chesterfield", *parts)
