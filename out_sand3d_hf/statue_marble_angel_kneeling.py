"""Kneeling memorial marble angel statue (1260x1180x1980 mm)."""
import sand3d as s3d

MARBLE = ("marble", "#ECE8DF")
CONCRETE = ("concrete", "#B4B6B0")


def build():
    parts = []

    # Low stepped marble and concrete memorial base (1260 x 1180 x 460 mm)
    base_1 = s3d.at(
        s3d.material(s3d.box("memorial_base_1", 1260, 1180, 220), *CONCRETE),
        x=0,
        y=0,
        z=0,
    )
    base_2 = s3d.at(
        s3d.material(s3d.box("memorial_base_2", 1040, 960, 240), *MARBLE),
        x=0,
        y=0,
        z=218,
    )
    parts.extend([base_1, base_2])

    # Small raised marble urn at front
    with s3d.facets(10):
        urn = s3d.at(
            s3d.material(
                s3d.revolve(
                    "memorial_urn",
                    s3d.poly([(0, 0), (110, 0), (75, 80), (160, 240), (130, 380), (150, 420), (0, 420)]),
                ),
                *MARBLE,
            ),
            x=0,
            y=-320,
            z=460,
        )
        parts.append(urn)

    # Kneeling draped marble figure bowing slightly forward over clasped hands
    draped_skirt = s3d.at(
        s3d.material(s3d.box("kneeling_drapery", 580, 620, 420), *MARBLE),
        x=0,
        y=100,
        z=456,
    )
    torso = s3d.at(
        s3d.material(s3d.box("angel_torso", 420, 300, 560), *MARBLE),
        x=0,
        y=20,
        z=840,
        rx=18,
    )
    head = s3d.at(
        s3d.material(s3d.box("angel_head", 210, 230, 250), *MARBLE),
        x=0,
        y=-120,
        z=1320,
        rx=24,
    )
    arms = s3d.at(
        s3d.material(s3d.box("clasped_arms", 320, 260, 180), *MARBLE),
        x=0,
        y=-220,
        z=880,
        rx=28,
    )
    parts.extend([draped_skirt, torso, head, arms])

    # Folded faceted geometric wings sweeping steeply upward behind shoulders to z=1980
    for sx in (-1, 1):
        wing_low = s3d.at(
            s3d.material(s3d.box(f"wing_lower_{sx}", 240, 120, 740), *MARBLE),
            x=sx * 240,
            y=110,
            z=1020,
            rx=-16,
            ry=-sx * 16,
        )
        wing_tip = s3d.at(
            s3d.material(s3d.box(f"wing_upper_{sx}", 190, 90, 620), *MARBLE),
            x=sx * 340,
            y=250,
            z=1390,
            rx=-20,
            ry=-sx * 22,
        )
        parts.extend([wing_low, wing_tip])

    return s3d.assembly("statue_marble_angel_kneeling", *parts)
