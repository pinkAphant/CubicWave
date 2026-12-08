"""Lakeside twin-pontoon party boat with Bimini canopy and helm console."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#C4CCD2")
PINE = ("pine", "#A67848")
FABRIC = ("fabric", "#385888")
STEEL = ("steel", "#343A40")

WIDTH = 2480
LENGTH = 6400
HEIGHT = 1980


def build():
    parts = []
    # Twin cylindrical aluminium pontoons seated at z=0
    with s3d.facets(12):
        pontoon_l = s3d.at(
            s3d.material(s3d.cylinder("pontoon_left", 480, LENGTH - 240), *ALUMINIUM),
            x=-920,
            y=0,
            z=240,
            rx=90,
        )
        pontoon_r = s3d.at(
            s3d.material(s3d.cylinder("pontoon_right", 480, LENGTH - 240), *ALUMINIUM),
            x=920,
            y=0,
            z=240,
            rx=90,
        )
        parts.extend([pontoon_l, pontoon_r])

    # Cross beams connecting pontoons
    for by in (-2200, 0, 2200):
        parts.append(
            s3d.at(s3d.material(s3d.box(f"cross_beam_{by}", WIDTH - 480, 140, 120), *ALUMINIUM), y=by, z=360)
        )

    # Pine deck
    deck = s3d.at(s3d.material(s3d.box("pine_deck", WIDTH, LENGTH, 120), *PINE), z=480)
    parts.append(deck)

    # Perimeter rails (top at z=1120)
    for sx in (-1180, 1180):
        for sy in (-2800, -1400, 0, 1400, 2800):
            parts.append(
                s3d.at(s3d.material(s3d.box(f"rail_post_{sx}_{sy}", 40, 40, 520), *STEEL), x=sx, y=sy, z=600)
            )
        parts.append(
            s3d.at(s3d.material(s3d.box(f"rail_top_{sx}", 44, LENGTH - 80, 40), *STEEL), x=sx, z=1080)
        )

    # Helm console at front (+Y)
    console = s3d.at(s3d.material(s3d.box("helm_console", 560, 480, 640), *ALUMINIUM), x=420, y=2400, z=600)
    parts.append(console)

    # Bimini sun canopy (top at z=1980)
    for sx in (-1040, 1040):
        for sy in (-1200, 1200):
            parts.append(
                s3d.at(s3d.material(s3d.box(f"canopy_post_{sx}_{sy}", 36, 36, 900), *STEEL), x=sx, y=sy, z=600)
            )
    bimini = s3d.at(s3d.material(s3d.box("bimini_canopy", WIDTH - 120, 2800, 60), *FABRIC), z=1920)
    parts.append(bimini)

    return s3d.assembly("marine_party_pontoon_boat", *parts)
