"""Stylized low-poly folk-art carousel rooster with layered tail feathers."""
import sand3d as s3d

RED = ("painted_metal", "#D83228")
GOLD = ("painted_metal", "#E8B820")
BRASS = ("brass", "#D8A84E")
TEAL = ("painted_metal", "#2A7B72")
CREAM = ("painted_metal", "#F2E8D0")

WIDTH = 680
DEPTH = 1420
HEIGHT = 1920


def build():
    parts = []
    with s3d.facets(12):
        # Plinth base seated at z=0
        plinth = s3d.at(
            s3d.material(s3d.cylinder("rooster_plinth", 420, 80), *BRASS),
            x=0,
            y=0,
            z=0,
        )
        # Brass pole rising from plinth into rooster belly
        pole = s3d.at(
            s3d.material(s3d.cylinder("rooster_brass_pole", 48, 1120), *BRASS),
            x=0,
            y=0,
            z=80,
        )
        parts.extend([plinth, pole])

    # Strutting rooster body (y=-220..+260, z=620..1080)
    body = s3d.at(
        s3d.material(s3d.box("rooster_body", 280, 480, 460), *RED),
        x=0,
        y=20,
        z=620,
    )
    # Layered tail feathers fanning up and back (y=+260..+710, z=820..1420)
    tail_main = s3d.at(
        s3d.material(s3d.box("rooster_tail_main", 220, 450, 120), *TEAL),
        x=0,
        y=485,
        z=860,
        rx=-35,
    )
    tail_left = s3d.at(
        s3d.material(s3d.box("rooster_tail_left", 140, 420, 90), *GOLD),
        x=-110,
        y=460,
        z=920,
        rx=-30,
        ry=18,
    )
    tail_right = s3d.at(
        s3d.material(s3d.box("rooster_tail_right", 140, 420, 90), *GOLD),
        x=110,
        y=460,
        z=920,
        rx=-30,
        ry=-18,
    )
    parts.extend([body, tail_main, tail_left, tail_right])

    # Neck & head (z=1080..1460)
    neck = s3d.at(
        s3d.material(s3d.box("rooster_neck", 160, 180, 260), *RED),
        x=0,
        y=-140,
        z=1040,
        rx=18,
    )
    head = s3d.at(
        s3d.material(s3d.box("rooster_head", 180, 220, 180), *RED),
        x=0,
        y=-220,
        z=1260,
    )
    # Crest (z=1440..1560)
    crest = s3d.at(
        s3d.material(s3d.box("rooster_crest", 48, 140, 120), *GOLD),
        x=0,
        y=-200,
        z=1440,
    )
    # Beak reaching y=-710 (total depth 1420 mm)
    beak = s3d.at(
        s3d.material(s3d.wedge("rooster_beak", 80, 220, 80), *GOLD),
        x=0,
        y=-440,
        z=1310,
        rx=180,
    )
    # Wattle
    wattle = s3d.at(
        s3d.material(s3d.box("rooster_wattle", 60, 60, 110), *GOLD),
        x=0,
        y=-320,
        z=1200,
    )
    parts.extend([neck, head, crest, beak, wattle])

    # Wings (x=-340..+340 = 680 mm wide)
    wing_l = s3d.at(
        s3d.material(s3d.box("rooster_wing_l", 40, 280, 220), *CREAM),
        x=-160,
        y=20,
        z=760,
    )
    wing_r = s3d.at(
        s3d.material(s3d.box("rooster_wing_r", 40, 280, 220), *CREAM),
        x=160,
        y=20,
        z=760,
    )
    parts.extend([wing_l, wing_r])

    # Strutting legs (z=80..620)
    for side, lx in [("left", -75), ("right", 75)]:
        leg = s3d.at(
            s3d.material(s3d.box(f"rooster_leg_{side}", 44, 44, 540), *GOLD),
            x=lx,
            y=-40,
            z=80,
        )
        foot = s3d.at(
            s3d.material(s3d.box(f"rooster_foot_{side}", 90, 140, 36), *GOLD),
            x=lx,
            y=-70,
            z=80,
        )
        parts.extend([leg, foot])

    return s3d.assembly("ev_carousel_ride_carousel_rooster", *parts)
