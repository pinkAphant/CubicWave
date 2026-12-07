"""Full-length standing bronze mayor statue pointing skyward."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9E9F")
MARBLE = ("marble", "#EAE6DC")
COPPER = ("copper", "#6B4228")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []

    # Two-step octagonal concrete & marble monument plinth (d=1320, z=0..1180)
    with s3d.facets(8):
        step_1 = s3d.at(
            s3d.material(s3d.cylinder("plinth_step_1", 1320, 260), *CONCRETE),
            x=0,
            y=0,
            z=0,
        )
        step_2 = s3d.at(
            s3d.material(s3d.cylinder("plinth_step_2", 960, 780), *MARBLE),
            x=0,
            y=0,
            z=258,
        )
        plinth_cap = s3d.at(
            s3d.material(s3d.cylinder("plinth_cap", 1060, 144), *CONCRETE),
            x=0,
            y=0,
            z=1036,
        )
        parts.extend([step_1, step_2, plinth_cap])

    tablet = s3d.at(
        s3d.material(s3d.box("brass_tablet", 460, 32, 320), *BRASS),
        x=0,
        y=-455,
        z=500,
    )
    parts.append(tablet)

    # Standing dark oxidized copper/brass figure (z = 1180 .. 3250)
    for sx in (-1, 1):
        boot = s3d.at(
            s3d.material(s3d.box(f"mayor_boot_{sx}", 150, 280, 140), *COPPER),
            x=sx * 145,
            y=-40,
            z=1178,
        )
        leg = s3d.at(
            s3d.material(s3d.box(f"mayor_leg_{sx}", 155, 165, 580), *COPPER),
            x=sx * 145,
            y=0,
            z=1310,
        )
        parts.extend([boot, leg])

    overcoat = s3d.at(
        s3d.material(s3d.box("mayor_overcoat", 520, 310, 1040), *COPPER),
        x=0,
        y=0,
        z=1660,
    )
    head = s3d.at(
        s3d.material(s3d.box("mayor_head", 220, 240, 260), *COPPER),
        x=0,
        y=-10,
        z=2690,
    )
    parts.extend([overcoat, head])

    # Left arm holding rolled scroll tube
    left_arm = s3d.at(
        s3d.material(s3d.box("mayor_left_arm", 130, 130, 560), *COPPER),
        x=-300,
        y=-20,
        z=2120,
    )
    with s3d.facets(8):
        scroll = s3d.at(
            s3d.material(s3d.cylinder("scroll_tube", 68, 360), *BRASS),
            x=-300,
            y=140,
            z=2140,
            rx=90,
        )
    parts.extend([left_arm, scroll])

    # Right arm extended forward-and-upward pointing across plaza
    right_arm = s3d.at(
        s3d.material(s3d.box("mayor_right_arm", 130, 130, 680), *COPPER),
        x=300,
        y=-40,
        z=2480,
        rx=48,
    )
    parts.append(right_arm)

    # Jaunty faceted top hat reaching z=3250
    with s3d.facets(8):
        hat_brim = s3d.at(
            s3d.material(s3d.cylinder("top_hat_brim", 360, 28), *COPPER),
            x=0,
            y=-10,
            z=2940,
        )
        hat_crown = s3d.at(
            s3d.material(s3d.cylinder("top_hat_crown", 230, 285), *COPPER),
            x=0,
            y=-10,
            z=2965,
        )
        parts.extend([hat_brim, hat_crown])

    return s3d.assembly("statue_bronze_mayor_pointing", *parts)
