"""Civic plaza bronze Atlas figure hoisting a giant brass armillary sphere."""
import sand3d as s3d

ROCK = ("rock", "#3E4246")
MARBLE = ("marble", "#DDD9CF")
COPPER = ("copper", "#6E442A")
BRASS = ("brass", "#D8AA48")


def build():
    parts = []

    # Stepped octagonal dark rock & marble pedestal (d=1500, z = 0 .. 980)
    with s3d.facets(8):
        plinth_1 = s3d.at(
            s3d.material(s3d.cylinder("pedestal_base", 1500, 280), *ROCK),
            x=0,
            y=0,
            z=0,
        )
        plinth_2 = s3d.at(
            s3d.material(s3d.cylinder("pedestal_shaft", 1180, 560), *MARBLE),
            x=0,
            y=0,
            z=278,
        )
        plinth_cap = s3d.at(
            s3d.material(s3d.cylinder("pedestal_cap", 1280, 144), *ROCK),
            x=0,
            y=0,
            z=836,
        )
        parts.extend([plinth_1, plinth_2, plinth_cap])

    # Kneeling blunt-faceted dark copper heroic Atlas figure (z = 980 .. 2260)
    for sx in (-1, 1):
        thigh = s3d.at(
            s3d.material(s3d.box(f"atlas_thigh_{sx}", 190, 420, 200), *COPPER),
            x=sx * 210,
            y=40,
            z=984,
        )
        calf = s3d.at(
            s3d.material(s3d.box(f"atlas_calf_{sx}", 155, 200, 420), *COPPER),
            x=sx * 210,
            y=180,
            z=976,
        )
        parts.extend([thigh, calf])

    torso = s3d.at(
        s3d.material(s3d.box("atlas_torso", 460, 290, 680), *COPPER),
        x=0,
        y=0,
        z=1160,
        rx=12,
    )
    shoulders = s3d.at(
        s3d.material(s3d.box("atlas_shoulders", 660, 310, 240), *COPPER),
        x=0,
        y=-40,
        z=1760,
    )
    head = s3d.at(
        s3d.material(s3d.box("atlas_head", 220, 240, 260), *COPPER),
        x=0,
        y=-90,
        z=1980,
    )
    parts.extend([torso, shoulders, head])

    # Raised forearms supporting armillary sphere
    for sx in (-1, 1):
        upper_arm = s3d.at(
            s3d.material(s3d.box(f"atlas_upper_arm_{sx}", 140, 140, 360), *COPPER),
            x=sx * 360,
            y=-40,
            z=1900,
            ry=-sx * 24,
        )
        forearm = s3d.at(
            s3d.material(s3d.box(f"atlas_forearm_{sx}", 130, 130, 340), *COPPER),
            x=sx * 430,
            y=-40,
            z=2140,
            ry=sx * 22,
        )
        parts.extend([upper_arm, forearm])

    # Four interlocking tilted 16-facet brass celestial torus rings (d=1220, z=2180..3400)
    with s3d.facets(16):
        for i, (rx_a, ry_a, dm, dw) in enumerate(
            ((0, 0, 1140, 76), (90, 0, 1140, 76), (45, 45, 1140, 76), (-45, 45, 1120, 68))
        ):
            ring = s3d.at(
                s3d.material(s3d.torus(f"armillary_ring_{i}", dm, dw), *BRASS),
                x=0,
                y=0,
                z=2790,
                rx=rx_a,
                ry=ry_a,
            )
            parts.append(ring)

    # Diagonal polar arrow rod pierced through z = 2180 .. 3418
    with s3d.facets(8):
        polar_rod = s3d.at(
            s3d.material(s3d.cylinder("polar_arrow_rod", 38, 1345), *BRASS),
            x=0,
            y=0,
            z=2180,
            ry=24,
        )
        parts.append(polar_rod)

    return s3d.assembly("statue_bronze_atlas_armillary", *parts)
