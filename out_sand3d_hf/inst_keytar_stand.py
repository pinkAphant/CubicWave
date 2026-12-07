"""Bold 1980s electric-red keytar synthesizer resting on a black steel cradle."""
import sand3d as s3d

STEEL = ("steel", "#24272B")
RUBBER = ("rubber", "#1B1E22")
RED = ("glossy_plastic", "#D93232")
WHITE = ("plastic", "#F4F2EC")
BLACK = ("plastic", "#1B1D21")
SILVER = ("aluminium", "#CFD5DC")

KEYTAR_Z = 285


def build():
    parts = []

    with s3d.facets(8):
        for sx in (-1, 1):
            base = s3d.at(
                s3d.material(s3d.cylinder(f"stand_base_{sx}", 20, 320), *STEEL),
                x=sx * 240,
                y=160,
                z=10,
                rx=90,
            )
            upright = s3d.at(
                s3d.material(s3d.cylinder(f"stand_upright_{sx}", 20, 380), *STEEL),
                x=sx * 240,
                y=38,
                z=10,
            )
            cradle = s3d.at(
                s3d.material(s3d.cylinder(f"stand_cradle_{sx}", 22, 110), *RUBBER),
                x=sx * 240,
                y=35,
                z=274,
                rx=72,
            )
            parts.extend([base, upright, cradle])

        crossbar = s3d.at(
            s3d.material(s3d.cylinder("stand_crossbar", 20, 480), *STEEL),
            x=-240,
            y=38,
            z=340,
            ry=90,
        )
        parts.append(crossbar)

    body_pts = [
        (-160, 0),
        (360, 0),
        (470, 85),
        (420, 215),
        (-160, 235),
        (-245, 195),
        (-470, 195),
        (-470, 128),
        (-235, 115),
    ]
    body = s3d.at(
        s3d.material(s3d.extrude("keytar_body", s3d.poly(body_pts), 56), *RED),
        x=0,
        y=28,
        z=KEYTAR_Z,
        rx=90,
    )
    parts.append(body)

    stripe = s3d.at(
        s3d.material(s3d.box("silver_stripe", 560, 10, 18), *SILVER),
        x=110,
        y=-32,
        z=KEYTAR_Z + 178,
    )
    neck_stripe = s3d.at(
        s3d.material(s3d.box("neck_silver_stripe", 210, 10, 14), *SILVER),
        x=-345,
        y=-32,
        z=KEYTAR_Z + 168,
    )
    parts.extend([stripe, neck_stripe])

    keybed = s3d.at(
        s3d.material(s3d.box("white_keybed", 520, 22, 92), *WHITE),
        x=120,
        y=-38,
        z=KEYTAR_Z + 18,
    )
    parts.append(keybed)

    for i in range(15):
        if i % 7 in (2, 6):
            continue
        bkey = s3d.at(
            s3d.material(s3d.box(f"black_key_{i}", 14, 14, 52), *BLACK),
            x=-116 + i * 32,
            y=-54,
            z=KEYTAR_Z + 56,
        )
        parts.append(bkey)

    ribbon = s3d.at(
        s3d.material(s3d.box("pitch_ribbon", 140, 12, 22), *WHITE),
        x=-365,
        y=-33,
        z=KEYTAR_Z + 136,
    )
    mod_trigger = s3d.at(
        s3d.material(s3d.box("mod_triggers", 46, 18, 28), *BLACK),
        x=-440,
        y=0,
        z=KEYTAR_Z + 190,
    )
    parts.extend([ribbon, mod_trigger])

    return s3d.assembly("inst_keytar_stand", *parts)
