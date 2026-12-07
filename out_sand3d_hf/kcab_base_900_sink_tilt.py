"""Modular 900mm kitchen sink-base cabinet with tilt-out sponge tray."""
import sand3d as s3d

BIRCH = ("birch", "#EAE4D8")
MARBLE = ("marble", "#E8E5DF")
CHROME = ("chrome", "#D2D7DC")


def build():
    parts = []

    # Carcass with 100mm toe kick (900 x 580 x 860)
    toe_kick = s3d.at(
        s3d.material(s3d.box("cabinet_toe_kick", 892, 500, 100), *BIRCH),
        x=0,
        y=30,
        z=0,
    )
    bot_deck = s3d.at(
        s3d.material(s3d.box("cabinet_bottom_deck", 900, 560, 24), *BIRCH),
        x=0,
        y=10,
        z=100,
    )
    back_panel = s3d.at(
        s3d.material(s3d.box("cabinet_back_panel", 892, 24, 736), *BIRCH),
        x=0,
        y=278,
        z=124,
    )
    side_l = s3d.at(
        s3d.material(s3d.box("cabinet_side_left", 24, 536, 736), *BIRCH),
        x=-438,
        y=-2,
        z=124,
    )
    side_r = s3d.at(
        s3d.material(s3d.box("cabinet_side_right", 24, 536, 736), *BIRCH),
        x=438,
        y=-2,
        z=124,
    )
    mid_rail = s3d.at(
        s3d.material(s3d.box("front_divider_rail", 852, 24, 24), *BIRCH),
        x=0,
        y=-258,
        z=676,
    )
    parts.extend([toe_kick, bot_deck, back_panel, side_l, side_r, mid_rail])

    # Marble countertop (900 x 600 x 40 at z=860..900) with 760x450 sink cutout
    top_front = s3d.at(
        s3d.material(s3d.box("marble_rim_front", 900, 75, 40), *MARBLE),
        x=0,
        y=-262,
        z=860,
    )
    top_back = s3d.at(
        s3d.material(s3d.box("marble_rim_back", 900, 75, 40), *MARBLE),
        x=0,
        y=262,
        z=860,
    )
    top_l = s3d.at(
        s3d.material(s3d.box("marble_rim_left", 70, 450, 40), *MARBLE),
        x=-415,
        y=0,
        z=860,
    )
    top_r = s3d.at(
        s3d.material(s3d.box("marble_rim_right", 70, 450, 40), *MARBLE),
        x=415,
        y=0,
        z=860,
    )
    parts.extend([top_front, top_back, top_l, top_r])

    # Upper front tip-out sponge tray
    tray_panel = s3d.at(
        s3d.material(s3d.box("sponge_tray_face", 844, 24, 144), *BIRCH),
        x=0,
        y=-271,
        z=706,
    )
    tray_bin = s3d.at(
        s3d.material(s3d.box("sponge_tray_pocket", 780, 56, 100), *BIRCH),
        x=0,
        y=-236,
        z=714,
    )
    tray_knob = s3d.at(
        s3d.material(s3d.box("sponge_tray_pull", 120, 18, 18), *CHROME),
        x=0,
        y=-291,
        z=770,
    )
    tray_group = s3d.group("sponge_tray_group", tray_panel, tray_bin, tray_knob)

    j_tray = s3d.joint(
        "sponge_tray_tilt",
        tray_group,
        on=s3d.bbox(mid_rail, "-Y+Z"),
        kind="revolute",
        axis="-X",
        range=(0, 45),
    )

    # Twin shaker lower doors
    for side, sx, anchor_w, ax, jname in (
        ("l", -222, side_l, "-Z", "door_l"),
        ("r", 222, side_r, "Z", "door_r"),
    ):
        d_panel = s3d.at(
            s3d.material(s3d.box(f"lower_door_panel_{side}", 440, 24, 560), *BIRCH),
            x=sx,
            y=-271,
            z=108,
        )
        d_pull = s3d.at(
            s3d.material(s3d.box(f"door_pull_{side}", 18, 18, 96), *CHROME),
            x=sx + (180 if side == "l" else -180),
            y=-291,
            z=540,
        )
        d_group = s3d.group(f"door_group_{side}", d_panel, d_pull)
        parts.append(
            s3d.joint(
                jname,
                d_group,
                on=s3d.bbox(anchor_w, "-X-Y" if side == "l" else "+X-Y"),
                kind="revolute",
                axis=ax,
                range=(0, 105),
            )
        )

    return s3d.assembly("kcab_base_900_sink_tilt", *parts, j_tray)
