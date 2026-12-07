"""Civic bronze founder portrait bust on a tall marble pedestal."""
import sand3d as s3d

MARBLE = ("marble", "#EAE6DC")
COPPER = ("copper", "#6E452B")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []

    # Stepped square marble pedestal (880x880 base tapering to 560x560 shaft, z=0..1360)
    base = s3d.at(
        s3d.material(s3d.box("pedestal_base", 880, 880, 240), *MARBLE),
        x=0,
        y=0,
        z=0,
    )
    shaft = s3d.at(
        s3d.material(
            s3d.loft(
                "pedestal_shaft",
                s3d.at(s3d.rect(720, 720), z=238),
                s3d.at(s3d.rect(560, 560), z=1220),
            ),
            *MARBLE,
        ),
        x=0,
        y=0,
        z=0,
    )
    cap = s3d.at(
        s3d.material(s3d.box("pedestal_cap", 680, 680, 142), *MARBLE),
        x=0,
        y=0,
        z=1218,
    )
    plaque = s3d.at(
        s3d.material(s3d.box("brass_name_plaque", 380, 24, 110), *BRASS),
        x=0,
        y=-348,
        z=1234,
    )
    parts.extend([base, shaft, cap, plaque])

    # Flared dark bronze/copper socle collar (z = 1360 .. 1500)
    with s3d.facets(10):
        socle = s3d.at(
            s3d.material(s3d.cone("socle_collar", 340, 144, d2=240), *COPPER),
            x=0,
            y=0,
            z=1358,
        )
        parts.append(socle)

    # Heroic blunt-faceted chest & coat-lapel shoulders (z = 1498 .. 1840)
    chest = s3d.at(
        s3d.material(s3d.box("founder_chest", 580, 320, 340), *COPPER),
        x=0,
        y=0,
        z=1498,
    )
    for sx in (-1, 1):
        lapel = s3d.at(
            s3d.material(s3d.box(f"coat_lapel_{sx}", 110, 44, 280), *COPPER),
            x=sx * 110,
            y=-165,
            z=1540,
            rz=sx * 12,
        )
        parts.append(lapel)

    # Stern faceted head, brow ridge, aquiline nose, handlebar mustache & sideburns to z=2140
    neck = s3d.at(
        s3d.material(s3d.box("founder_neck", 170, 170, 110), *COPPER),
        x=0,
        y=0,
        z=1820,
    )
    head = s3d.at(
        s3d.material(s3d.box("founder_head", 230, 260, 260), *COPPER),
        x=0,
        y=-10,
        z=1880,
    )
    brow = s3d.at(
        s3d.material(s3d.box("brow_ridge", 210, 46, 44), *COPPER),
        x=0,
        y=-142,
        z=2035,
    )
    nose = s3d.at(
        s3d.material(s3d.box("aquiline_nose", 46, 56, 86), *COPPER),
        x=0,
        y=-152,
        z=1960,
    )
    mustache = s3d.at(
        s3d.material(s3d.box("handlebar_mustache", 220, 52, 42), *COPPER),
        x=0,
        y=-146,
        z=1925,
    )
    for sx in (-1, 1):
        sideburn = s3d.at(
            s3d.material(s3d.box(f"mutton_chop_{sx}", 46, 120, 160), *COPPER),
            x=sx * 118,
            y=-30,
            z=1900,
        )
        parts.append(sideburn)

    parts.extend([neck, head, brow, nose, mustache])
    return s3d.assembly("statue_bronze_founder_bust", *parts)
