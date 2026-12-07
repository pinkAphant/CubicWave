"""Tall rolling steel warehouse stock-picking safety stair ladder."""
import sand3d as s3d

GREY = ("painted_metal", "#4A525A")
STEEL = ("brushed_steel", "#AEB6BE")
YELLOW = ("painted_metal", "#E8B820")
CASTER = ("rubber", "#22252A")

DECK_Z = 1440


def build():
    parts = []

    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_wheel_{sx}_{sy}", 110, 42), *CASTER),
                    x=sx * 335 - 21,
                    y=sy * 760,
                    z=55,
                    ry=90,
                )
                parts.append(wheel)

    pedal = s3d.at(
        s3d.material(s3d.box("floor_lock_pedal", 220, 90, 26), *YELLOW),
        x=0,
        y=-820,
        z=75,
    )
    parts.append(pedal)

    for sx in (-1, 1):
        px = sx * 340
        base_rail = s3d.at(
            s3d.material(s3d.box(f"base_rail_{sx}", 46, 1600, 46), *GREY),
            x=px,
            y=0,
            z=72,
        )
        rear_post = s3d.at(
            s3d.material(s3d.box(f"rear_post_{sx}", 34, 34, DECK_Z - 94), *GREY),
            x=px,
            y=768,
            z=74,
        )
        stringer = s3d.at(
            s3d.material(s3d.box(f"stair_stringer_{sx}", 38, 46, 1720), *GREY),
            x=px,
            y=-760,
            z=76,
            rx=-36,
        )
        parts.extend([base_rail, rear_post, stringer])

    front_cross = s3d.at(
        s3d.material(s3d.box("front_cross_bar", 680, 30, 30), *GREY),
        x=0,
        y=-777,
        z=80,
    )
    rear_cross = s3d.at(
        s3d.material(s3d.box("rear_cross_bar", 680, 30, 30), *GREY),
        x=0,
        y=777,
        z=80,
    )
    parts.extend([front_cross, rear_cross])

    for i in range(6):
        tz = 240 + i * 200
        ty = -660 + i * 145
        tread = s3d.at(
            s3d.material(s3d.box(f"stair_tread_{i}", 660, 210, 28), *STEEL),
            x=0,
            y=ty,
            z=tz,
        )
        parts.append(tread)

    top_deck = s3d.at(
        s3d.material(s3d.box("top_standing_deck", 680, 620, 38), *STEEL),
        x=0,
        y=490,
        z=DECK_Z - 38,
    )
    parts.append(top_deck)

    with s3d.facets(6):
        for sx in (-1, 1):
            px = sx * 362
            guard_rear = s3d.at(
                s3d.material(s3d.cylinder(f"guard_post_rear_{sx}", 34, 880), *YELLOW),
                x=px,
                y=780,
                z=DECK_Z - 20,
            )
            guard_front = s3d.at(
                s3d.material(s3d.cylinder(f"guard_post_front_{sx}", 34, 880), *YELLOW),
                x=px,
                y=200,
                z=DECK_Z - 20,
            )
            guard_top_side = s3d.at(
                s3d.material(s3d.cylinder(f"guard_rail_side_{sx}", 34, 600), *YELLOW),
                x=px,
                y=790,
                z=2300,
                rx=90,
            )
            handrail = s3d.at(
                s3d.material(s3d.cylinder(f"handrail_{sx}", 34, 1680), *YELLOW),
                x=px,
                y=-290,
                z=880,
                rx=-36,
            )
            handrail_post = s3d.at(
                s3d.material(s3d.cylinder(f"handrail_front_post_{sx}", 34, 820), *YELLOW),
                x=px,
                y=-780,
                z=76,
            )
            parts.extend([guard_rear, guard_front, guard_top_side, handrail, handrail_post])

        guard_top_back = s3d.at(
            s3d.material(s3d.cylinder("guard_rail_back", 34, 724), *YELLOW),
            x=-362,
            y=780,
            z=2300,
            ry=90,
        )
        guard_mid_back = s3d.at(
            s3d.material(s3d.cylinder("guard_mid_back", 28, 724), *YELLOW),
            x=-362,
            y=780,
            z=1880,
            ry=90,
        )
        parts.extend([guard_top_back, guard_mid_back])

    return s3d.assembly("ind_rolling_warehouse_ladder", *parts)
