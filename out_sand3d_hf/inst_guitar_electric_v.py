"""Angular Flying-V electric guitar resting on a tripod floor cradle."""
import sand3d as s3d

STEEL = ("steel", "#25282D")
RUBBER = ("rubber", "#1A1C20")
WHITE = ("glossy_plastic", "#F2F1EC")
BRASS = ("brass", "#DFB24C")
CHROME = ("chrome", "#DFE4EA")
WALNUT = ("walnut", "#5B3B22")
DARK = ("painted_metal", "#1D2024")

BODY_T = 42
GUITAR_Z = 95


def build():
    parts = []

    with s3d.facets(8):
        for sx in (-1, 1):
            foot_f = s3d.at(
                s3d.material(s3d.cylinder(f"cradle_foot_f_{sx}", 24, 22), *RUBBER),
                x=sx * 160,
                y=-178,
                z=0,
            )
            cradle_arm = s3d.at(
                s3d.material(s3d.cylinder(f"cradle_arm_{sx}", 20, 130), *RUBBER),
                x=sx * 110,
                y=42,
                z=95,
                rx=82,
            )
            parts.extend([foot_f, cradle_arm])

        front_bar = s3d.at(
            s3d.material(s3d.cylinder("cradle_front_bar", 18, 320), *STEEL),
            x=-160,
            y=-178,
            z=10,
            ry=90,
        )
        leg_f = s3d.at(
            s3d.material(s3d.cylinder("cradle_leg_front", 20, 290), *STEEL),
            x=0,
            y=-176,
            z=10,
            rx=-40,
        )
        leg_b = s3d.at(
            s3d.material(s3d.cylinder("cradle_leg_back", 20, 290), *STEEL),
            x=0,
            y=176,
            z=10,
            rx=40,
        )
        foot_b = s3d.at(
            s3d.material(s3d.cylinder("cradle_foot_back", 26, 22), *RUBBER),
            x=0,
            y=177,
            z=0,
        )
        cradle_bar = s3d.at(
            s3d.material(s3d.cylinder("cradle_cross_bar", 18, 220), *STEEL),
            x=-110,
            y=12,
            z=95,
            ry=90,
        )
        collar = s3d.at(
            s3d.material(s3d.cylinder("cradle_collar", 44, 52), *STEEL),
            x=0,
            y=0,
            z=210,
        )
        stem = s3d.at(
            s3d.material(s3d.cylinder("cradle_stem", 22, 500), *STEEL),
            x=0,
            y=12,
            z=90,
        )
        neck_yoke = s3d.at(
            s3d.material(s3d.box("cradle_yoke", 76, 36, 24), *RUBBER),
            x=0,
            y=8,
            z=578,
        )
        parts.extend([front_bar, leg_f, leg_b, foot_b, cradle_bar, collar, stem, neck_yoke])

    v_pts = [
        (-240, 0),
        (-176, 0),
        (-28, 220),
        (28, 220),
        (176, 0),
        (240, 0),
        (86, 360),
        (46, 396),
        (-46, 396),
        (-86, 360),
    ]
    body = s3d.at(
        s3d.material(s3d.extrude("flying_v_body", s3d.poly(v_pts), BODY_T), *WHITE),
        x=0,
        y=21,
        z=GUITAR_Z,
        rx=90,
    )
    parts.append(body)

    pg_pts = [
        (-90, 210),
        (0, 275),
        (90, 210),
        (68, 354),
        (-68, 354),
    ]
    pickguard = s3d.at(
        s3d.material(s3d.extrude("brass_pickguard", s3d.poly(pg_pts), 10), *BRASS),
        x=0,
        y=-19,
        z=GUITAR_Z,
        rx=90,
    )
    parts.append(pickguard)

    for i, hz in enumerate((250, 315)):
        hb = s3d.at(
            s3d.material(s3d.box(f"humbucker_{i}", 72, 14, 34), *DARK),
            x=0,
            y=-34,
            z=GUITAR_Z + hz,
        )
        parts.append(hb)

    bridge = s3d.at(
        s3d.material(s3d.box("chrome_bridge", 84, 14, 24), *CHROME),
        x=0,
        y=-28,
        z=GUITAR_Z + 195,
    )
    parts.append(bridge)

    neck = s3d.at(
        s3d.material(s3d.box("walnut_neck", 46, 24, 424), *WALNUT),
        x=0,
        y=0,
        z=GUITAR_Z + 394,
    )
    head_pts = [(-24, 0), (24, 0), (54, 145), (0, 190), (-54, 145)]
    headstock = s3d.at(
        s3d.material(s3d.extrude("arrowhead_headstock", s3d.poly(head_pts), 20), *WHITE),
        x=0,
        y=10,
        z=GUITAR_Z + 815,
        rx=90,
    )
    parts.extend([neck, headstock])

    with s3d.facets(8):
        for sx in (-1, 1):
            for i in range(3):
                tx = -56 - i * 8 if sx < 0 else 32 + i * 8
                tuner = s3d.at(
                    s3d.material(s3d.cylinder(f"tuner_{sx}_{i}", 12, 24), *CHROME),
                    x=tx,
                    y=0,
                    z=GUITAR_Z + 855 + i * 36,
                    ry=90,
                )
                parts.append(tuner)

    return s3d.assembly("inst_guitar_electric_v", *parts)
