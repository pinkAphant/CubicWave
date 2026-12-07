"""Tropical mango-crate delivery scooter with fat rubber tires, slatted rear cargo box, golden mangoes, and steerable handlebar fork."""
import sand3d as s3d

WHEEL_D = 360
TIRE_W = 110
DECK_Z = 210

MANGO = ("glossy_plastic", "#F5A623")
CORAL = ("painted_metal", "#E5593F")
TEAK = ("walnut", "#6E4222")
BAMBOO = ("pine", "#D8B36C")
RUBBER = ("rubber", "#242629")
CHROME = ("chrome", "#D8DEE4")
BRASS = ("brass", "#D8A84E")
LEAF = ("leaf", "#2E7D4F")
LIGHT = ("light", "#FFE699")


def build():
    parts = []
    with s3d.facets(12):
        # Rear wheel seated at z = 0..360 (center z = 180), centered on x = 0 via x = -h/2
        rear_tire = s3d.at(
            s3d.material(s3d.cylinder("rear_tire", WHEEL_D, TIRE_W), *RUBBER),
            x=-TIRE_W // 2, y=460, z=WHEEL_D // 2, ry=90,
        )
        rear_hub = s3d.at(
            s3d.material(s3d.cylinder("rear_wheel_hub", 160, TIRE_W + 24), *BRASS),
            x=-(TIRE_W + 24) // 2, y=460, z=WHEEL_D // 2, ry=90,
        )
        # Front wheel seated at z = 0..360 (center z = 180), centered on x = 0 via x = -h/2
        front_tire = s3d.at(
            s3d.material(s3d.cylinder("front_tire", WHEEL_D, TIRE_W), *RUBBER),
            x=-TIRE_W // 2, y=-520, z=WHEEL_D // 2, ry=90,
        )
        front_hub = s3d.at(
            s3d.material(s3d.cylinder("front_wheel_hub", 160, TIRE_W + 24), *BRASS),
            x=-(TIRE_W + 24) // 2, y=-520, z=WHEEL_D // 2, ry=90,
        )
        parts.extend([rear_tire, rear_hub, front_tire, front_hub])

    # Step-through chassis floorboard bridging front head tube to rear cowl
    deck = s3d.at(
        s3d.material(s3d.box("chassis_floorboard", 280, 740, 60), *MANGO),
        y=-60, z=DECK_Z,
    )
    rear_cowl = s3d.at(
        s3d.material(s3d.box("rear_fender_cowl", 300, 420, 260), *CORAL),
        y=460, z=DECK_Z - 10,
    )
    seat_post = s3d.at(
        s3d.material(s3d.box("seat_pedestal", 180, 220, 210), *MANGO),
        y=220, z=DECK_Z + 60,
    )
    saddle = s3d.at(
        s3d.material(s3d.box("leather_saddle", 240, 320, 70), *TEAK),
        y=220, z=DECK_Z + 270,
    )
    head_tube = s3d.at(
        s3d.material(s3d.box("steering_head_tube", 120, 140, 420), *CORAL),
        y=-450, z=DECK_Z + 60,
    )
    parts.extend([deck, rear_cowl, seat_post, saddle, head_tube])

    # Rear slatted mango-crate cargo box (carved cavity) seated flush on rear_cowl
    crate = s3d.box("cargo_crate_body", 380, 340, 220)
    crate_cav = s3d.at(s3d.box("cargo_crate_cavity", 330, 290, 190), z=30)
    crate = s3d.cut(crate, crate_cav)
    s3d.material(crate, *BAMBOO)
    s3d.at(crate, y=490, z=DECK_Z + 250)
    parts.append(crate)

    # Sculpted mangoes seated on crate inner floor
    with s3d.facets(10):
        for i, (mx, my) in enumerate(((-80, 440), (70, 460), (0, 540))):
            mz = DECK_Z + 280
            fruit = s3d.at(
                s3d.material(s3d.sphere(f"crate_mango_{i}", 110), *MANGO),
                x=mx, y=my, z=mz,
            )
            leaf = s3d.at(
                s3d.material(s3d.box(f"crate_mango_leaf_{i}", 44, 18, 28), *LEAF),
                x=mx + 20, y=my, z=mz + 100,
            )
            parts.extend([fruit, leaf])

    # Articulated steerable front fork + handlebar + headlamp
    with s3d.facets(10):
        stem = s3d.at(
            s3d.material(s3d.cylinder("handlebar_stem", 48, 340), *CHROME),
            y=-450, z=DECK_Z + 440,
        )
        bar = s3d.at(
            s3d.material(s3d.cylinder("handlebar_crossbar", 32, 500), *CHROME),
            x=-250, y=-450, z=DECK_Z + 776, ry=90,
        )
        grip_l = s3d.at(
            s3d.material(s3d.cylinder("grip_left", 44, 120), *RUBBER),
            x=-290, y=-450, z=DECK_Z + 776, ry=90,
        )
        grip_r = s3d.at(
            s3d.material(s3d.cylinder("grip_right", 44, 120), *RUBBER),
            x=170, y=-450, z=DECK_Z + 776, ry=90,
        )
        lamp_shell = s3d.at(
            s3d.material(s3d.cylinder("headlamp_shell", 130, 90), *BRASS),
            y=-470, z=DECK_Z + 680, rx=90,
        )
        lamp_lens = s3d.at(
            s3d.material(s3d.cylinder("headlamp_lens", 110, 20), *LIGHT),
            y=-555, z=DECK_Z + 680, rx=90,
        )
    fork_grp = s3d.group("steering_fork_group", stem, bar, grip_l, grip_r, lamp_shell, lamp_lens)
    s3d.joint(
        "scooter_steer_joint",
        fork_grp,
        on=s3d.bbox(head_tube, "+Z"),
        kind="revolute",
        axis="Z",
        range=(-42, 42),
    )
    parts.append(fork_grp)

    return s3d.assembly("mng_mango_crate_scooter", *parts)
