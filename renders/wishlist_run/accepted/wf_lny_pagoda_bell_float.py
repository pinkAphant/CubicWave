"""Mobile pagoda bell parade float with 2-tier temple roof and suspended brass bell."""
import sand3d as s3d

OAK = ("oak", "#5A3520")
BRASS = ("brass", "#9E7B3F")
CRIMSON = ("painted_metal", "#8C2424")
GOLD = ("brass", "#D4A843")

W, D, H = 2500, 1200, 2400


def build():
    parts = []
    # Wheeled oak carriage base (z=180..320)
    for sx in (-1020, 1020):
        for sy in (-480, 480):
            with s3d.facets(8):
                wheel = s3d.at(s3d.cylinder(f"carriage_wheel_{sx}_{sy}", 320, 80), x=sx - 40, y=sy, z=160, ry=90)
                parts.append(s3d.material(wheel, *OAK))
    deck = s3d.at(s3d.box("carriage_deck", W, D, 140), z=180)
    parts.append(s3d.material(deck, *OAK))

    # 4 oak corner posts (z=320..1480)
    for sx in (-1080, 1080):
        for sy in (-480, 480):
            post = s3d.at(s3d.box(f"pagoda_post_{sx}_{sy}", 110, 110, 1160), x=sx, y=sy, z=320)
            parts.append(s3d.material(post, *OAK))

    # Lower tier roof (z=1480..1720)
    roof_low = s3d.at(s3d.wedge("pagoda_roof_lower", W, D, 240, top=1600), z=1480)
    parts.append(s3d.material(roof_low, *CRIMSON))

    # Upper tier roof (z=1720..2240)
    roof_up = s3d.at(s3d.wedge("pagoda_roof_upper", 1600, 860, 520, top=240), z=1720)
    parts.append(s3d.material(roof_up, *CRIMSON))

    # Crown finial (z=2240..2400)
    with s3d.facets(8):
        finial = s3d.at(s3d.sphere("pagoda_finial", 160), z=2240)
        parts.append(s3d.material(finial, *GOLD))

    # Suspended brass bell (z=1040..1480)
    with s3d.facets(8):
        bell = s3d.at(s3d.cone("pagoda_bell", 420, 440, d2=220), z=1040)
        parts.append(s3d.material(bell, *BRASS))

    return s3d.assembly("wf_lny_pagoda_bell_float", *parts)
