"""1500mm butcher-block kitchen island with doors, drawers, and towel bar."""
import sand3d as s3d

NAVY = ("birch", "#364B5E")
OAK = ("oak", "#AF814E")
CHROME = ("chrome", "#CFD6DD")


def build():
    parts = []

    # Navy-painted birch base cabinet (1440 x 580 x 850 at y=-130)
    toe_kick = s3d.at(
        s3d.material(s3d.box("island_toe_kick", 1420, 500, 100), *NAVY),
        x=0,
        y=-110,
        z=0,
    )
    bot_deck = s3d.at(
        s3d.material(s3d.box("island_bot_deck", 1440, 580, 24), *NAVY),
        x=0,
        y=-130,
        z=100,
    )
    back_panel = s3d.at(
        s3d.material(s3d.box("island_back_panel", 1432, 24, 726), *NAVY),
        x=0,
        y=144,
        z=124,
    )
    side_l = s3d.at(
        s3d.material(s3d.box("island_side_left", 28, 556, 726), *NAVY),
        x=-706,
        y=-142,
        z=124,
    )
    side_r = s3d.at(
        s3d.material(s3d.box("island_side_right", 28, 556, 726), *NAVY),
        x=706,
        y=-142,
        z=124,
    )
    mid_shelf = s3d.at(
        s3d.material(s3d.box("island_mid_shelf", 1384, 520, 22), *NAVY),
        x=0,
        y=-130,
        z=390,
    )
    drawer_divider = s3d.at(
        s3d.material(s3d.box("island_drawer_divider", 1384, 520, 22), *NAVY),
        x=0,
        y=-130,
        z=660,
    )
    butcher_top = s3d.at(
        s3d.material(s3d.box("oak_butcher_block", 1500, 860, 50), *OAK),
        x=0,
        y=0,
        z=850,
    )
    parts.extend([toe_kick, bot_deck, back_panel, side_l, side_r, mid_shelf, drawer_divider, butcher_top])

    # Chrome side towel rail on -X end
    towel_bar = s3d.at(
        s3d.material(s3d.box("chrome_towel_rail", 18, 440, 18), *CHROME),
        x=-740,
        y=-140,
        z=740,
    )
    towel_bkt_a = s3d.at(
        s3d.material(s3d.box("towel_bracket_a", 24, 24, 24), *CHROME),
        x=-726,
        y=-340,
        z=737,
    )
    towel_bkt_b = s3d.at(
        s3d.material(s3d.box("towel_bracket_b", 24, 24, 24), *CHROME),
        x=-726,
        y=60,
        z=737,
    )
    parts.extend([towel_bar, towel_bkt_a, towel_bkt_b])

    # Two upper sliding drawers
    for side, sx, jname in (("l", -346, "drawer_l"), ("r", 346, "drawer_r")):
        d_box = s3d.at(
            s3d.material(s3d.box(f"island_drawer_{side}", 680, 520, 154), *NAVY),
            x=sx,
            y=-140,
            z=688,
        )
        d_pull = s3d.at(
            s3d.material(s3d.box(f"drawer_pull_{side}", 140, 24, 18), *CHROME),
            x=sx,
            y=-408,
            z=756,
        )
        d_group = s3d.group(f"drawer_group_{side}", d_box, d_pull)
        parts.append(
            s3d.joint(
                jname,
                d_group,
                on=s3d.bbox(back_panel, "-Y+Z"),
                kind="prismatic",
                axis="-Y",
                range=(0, 380),
            )
        )

    # Twin hinged lower doors
    for side, sx, anchor_w, ax, jname in (
        ("l", -346, side_l, "-Z", "door_l"),
        ("r", 346, side_r, "Z", "door_r"),
    ):
        dr_panel = s3d.at(
            s3d.material(s3d.box(f"island_door_{side}", 688, 24, 548), *NAVY),
            x=sx,
            y=-400,
            z=108,
        )
        dr_pull = s3d.at(
            s3d.material(s3d.box(f"door_pull_{side}", 18, 18, 96), *CHROME),
            x=sx + (290 if side == "l" else -290),
            y=-418,
            z=540,
        )
        dr_group = s3d.group(f"door_group_{side}", dr_panel, dr_pull)
        parts.append(
            s3d.joint(
                jname,
                dr_group,
                on=s3d.bbox(anchor_w, "-X-Y" if side == "l" else "+X-Y"),
                kind="revolute",
                axis=ax,
                range=(0, 105),
            )
        )

    return s3d.assembly("kitchen_island_butcher_1500", *parts)
