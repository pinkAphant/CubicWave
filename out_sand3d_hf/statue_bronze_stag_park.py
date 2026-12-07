"""Noble bronze park stag sculpture standing atop a low rock outcrop."""
import sand3d as s3d

ROCK = ("rock", "#65696E")
CONCRETE = ("concrete", "#8C9092")
COPPER = ("copper", "#6E442A")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []

    # Faceted rock-and-concrete mound plinth (1120 x 1980 x 580 mm)
    plinth_base = s3d.at(
        s3d.material(s3d.box("plinth_concrete_base", 1120, 1980, 220), *CONCRETE),
        x=0,
        y=0,
        z=0,
    )
    with s3d.facets(8):
        rock_mound = s3d.at(
            s3d.material(
                s3d.loft(
                    "rock_outcrop",
                    s3d.at(s3d.ellipse(1060, 1880), z=215),
                    s3d.at(s3d.ellipse(880, 1520), z=440),
                    s3d.at(s3d.ellipse(760, 1280), z=580),
                ),
                *ROCK,
            ),
            x=0,
            y=0,
            z=0,
        )
        parts.extend([plinth_base, rock_mound])

    # Angular oxidized copper/brass deer body with 4 tapered legs grounded on rock
    for sx in (-1, 1):
        for sy, leg_y in ((-1, -440), (1, 440)):
            leg = s3d.at(
                s3d.material(s3d.box(f"stag_leg_{sx}_{sy}", 84, 110, 680), *COPPER),
                x=sx * 165,
                y=leg_y,
                z=570,
            )
            parts.append(leg)

    body = s3d.at(
        s3d.material(s3d.box("stag_body", 410, 1080, 440), *COPPER),
        x=0,
        y=0,
        z=1180,
    )
    chest = s3d.at(
        s3d.material(s3d.box("stag_chest", 380, 340, 480), *COPPER),
        x=0,
        y=-400,
        z=1240,
    )
    tail = s3d.at(
        s3d.material(s3d.box("stag_tail", 90, 140, 160), *COPPER),
        x=0,
        y=550,
        z=1460,
        rx=-25,
    )
    # Proud upright neck & wedge muzzle
    neck = s3d.at(
        s3d.material(s3d.box("stag_neck", 220, 240, 560), *COPPER),
        x=0,
        y=-460,
        z=1560,
        rx=18,
    )
    head = s3d.at(
        s3d.material(s3d.box("stag_head", 190, 260, 200), *COPPER),
        x=0,
        y=-600,
        z=1980,
    )
    muzzle = s3d.at(
        s3d.material(s3d.box("stag_muzzle", 120, 190, 120), *COPPER),
        x=0,
        y=-780,
        z=1970,
    )
    parts.extend([body, chest, tail, neck, head, muzzle])

    # Symmetric multi-tine branching brass antler rack reaching z=2680
    for sx in (-1, 1):
        ear = s3d.at(
            s3d.material(s3d.box(f"stag_ear_{sx}", 50, 110, 90), *COPPER),
            x=sx * 115,
            y=-530,
            z=2110,
            ry=sx * 28,
        )
        beam = s3d.at(
            s3d.material(s3d.box(f"antler_beam_{sx}", 54, 54, 600), *BRASS),
            x=sx * 110,
            y=-550,
            z=2140,
            ry=sx * 32,
        )
        tine_f = s3d.at(
            s3d.material(s3d.box(f"antler_brow_tine_{sx}", 40, 220, 40), *BRASS),
            x=sx * 210,
            y=-640,
            z=2340,
            rx=22,
        )
        tine_u = s3d.at(
            s3d.material(s3d.box(f"antler_crown_tine_{sx}", 40, 40, 280), *BRASS),
            x=sx * 350,
            y=-550,
            z=2400,
            ry=sx * 12,
        )
        parts.extend([ear, beam, tine_f, tine_u])

    return s3d.assembly("statue_bronze_stag_park", *parts)
