"""Tall farmhouse dining china hutch cabinet with glass display doors."""
import sand3d as s3d

CREAM = ("birch", "#EBE5D9")
OAK = ("oak", "#A57848")
GLASS = ("glass", "#D8EAF0")
BRASS = ("brass", "#C89B42")


def build():
    parts = []

    # Lower buffet base (1320 x 440 x 820, oak counter at z=820..860)
    bot_plate = s3d.at(
        s3d.material(s3d.box("buffet_bot_plate", 1320, 440, 60), *CREAM),
        x=0,
        y=20,
        z=0,
    )
    back_panel = s3d.at(
        s3d.material(s3d.box("buffet_back_panel", 1312, 24, 760), *CREAM),
        x=0,
        y=224,
        z=60,
    )
    side_l = s3d.at(
        s3d.material(s3d.box("buffet_side_left", 32, 416, 760), *CREAM),
        x=-644,
        y=8,
        z=60,
    )
    side_r = s3d.at(
        s3d.material(s3d.box("buffet_side_right", 32, 416, 760), *CREAM),
        x=644,
        y=8,
        z=60,
    )
    lower_shelf = s3d.at(
        s3d.material(s3d.box("buffet_mid_shelf", 1256, 390, 22), *CREAM),
        x=0,
        y=12,
        z=340,
    )
    drawer_rail = s3d.at(
        s3d.material(s3d.box("buffet_drawer_rail", 1256, 390, 24), *CREAM),
        x=0,
        y=12,
        z=620,
    )
    oak_counter = s3d.at(
        s3d.material(s3d.box("oak_serving_counter", 1320, 480, 40), *OAK),
        x=0,
        y=0,
        z=820,
    )
    parts.extend([bot_plate, back_panel, side_l, side_r, lower_shelf, drawer_rail, oak_counter])

    # Recessed upper china hutch (1260 x 340 x 1180 at z=860..2040, y=+70)
    upper_back = s3d.at(
        s3d.material(s3d.box("hutch_upper_back", 1252, 24, 1160), *CREAM),
        x=0,
        y=224,
        z=860,
    )
    upper_l = s3d.at(
        s3d.material(s3d.box("hutch_upper_left", 30, 316, 1180), *CREAM),
        x=-615,
        y=58,
        z=860,
    )
    upper_r = s3d.at(
        s3d.material(s3d.box("hutch_upper_right", 30, 316, 1180), *CREAM),
        x=615,
        y=58,
        z=860,
    )
    upper_top = s3d.at(
        s3d.material(s3d.box("hutch_upper_crown", 1260, 340, 48), *CREAM),
        x=0,
        y=70,
        z=1992,
    )
    parts.extend([upper_back, upper_l, upper_r, upper_top])

    for idx, sz in enumerate((1120, 1415, 1710)):
        shelf = s3d.at(
            s3d.material(s3d.box(f"display_shelf_{idx}", 1200, 290, 20), *CREAM),
            x=0,
            y=64,
            z=sz,
        )
        parts.append(shelf)

    # Cutlery drawers
    for side, sx, jname in (("l", -312, "drawer_l"), ("r", 312, "drawer_r")):
        d_box = s3d.at(
            s3d.material(s3d.box(f"cutlery_drawer_{side}", 600, 380, 150), *CREAM),
            x=sx,
            y=0,
            z=650,
        )
        d_pull = s3d.at(
            s3d.material(s3d.box(f"drawer_pull_{side}", 120, 18, 18), *BRASS),
            x=sx,
            y=-198,
            z=716,
        )
        d_group = s3d.group(f"drawer_group_{side}", d_box, d_pull)
        parts.append(
            s3d.joint(
                jname,
                d_group,
                on=s3d.bbox(back_panel, "-Y+Z"),
                kind="prismatic",
                axis="-Y",
                range=(0, 320),
            )
        )

    # Lower cupboard doors
    for side, sx, anchor_w, ax, jname in (
        ("l", -316, side_l, "-Z", "lower_door_l"),
        ("r", 316, side_r, "Z", "lower_door_r"),
    ):
        ld_panel = s3d.at(
            s3d.material(s3d.box(f"lower_door_panel_{side}", 624, 24, 548), *CREAM),
            x=sx,
            y=-208,
            z=66,
        )
        ld_knob = s3d.at(
            s3d.material(s3d.box(f"lower_door_knob_{side}", 18, 18, 44), *BRASS),
            x=sx + (260 if side == "l" else -260),
            y=-228,
            z=540,
        )
        ld_group = s3d.group(f"lower_door_group_{side}", ld_panel, ld_knob)
        parts.append(
            s3d.joint(
                jname,
                ld_group,
                on=s3d.bbox(anchor_w, "-X-Y" if side == "l" else "+X-Y"),
                kind="revolute",
                axis=ax,
                range=(0, 105),
            )
        )

    # Upper mullioned glass doors
    for side, sx, anchor_w, ax, jname in (
        ("l", -298, upper_l, "-Z", "upper_door_l"),
        ("r", 298, upper_r, "Z", "upper_door_r"),
    ):
        stile_o = s3d.at(
            s3d.material(s3d.box(f"upper_stile_out_{side}", 44, 24, 872), *CREAM),
            x=sx + (-276 if side == "l" else 276),
            y=-104,
            z=1120,
        )
        stile_i = s3d.at(
            s3d.material(s3d.box(f"upper_stile_in_{side}", 44, 24, 872), *CREAM),
            x=sx + (276 if side == "l" else -276),
            y=-104,
            z=1120,
        )
        rail_t = s3d.at(
            s3d.material(s3d.box(f"upper_rail_top_{side}", 508, 24, 44), *CREAM),
            x=sx,
            y=-104,
            z=1948,
        )
        rail_b = s3d.at(
            s3d.material(s3d.box(f"upper_rail_bot_{side}", 508, 24, 44), *CREAM),
            x=sx,
            y=-104,
            z=1120,
        )
        glass = s3d.at(
            s3d.material(s3d.box(f"upper_door_glass_{side}", 508, 10, 784), *GLASS),
            x=sx,
            y=-104,
            z=1164,
        )
        ud_group = s3d.group(
            f"upper_door_group_{side}", stile_o, stile_i, rail_t, rail_b, glass
        )
        parts.append(
            s3d.joint(
                jname,
                ud_group,
                on=s3d.bbox(anchor_w, "-X-Y" if side == "l" else "+X-Y"),
                kind="revolute",
                axis=ax,
                range=(0, 105),
            )
        )

    return s3d.assembly("hutch_cabinet_china_farmhouse", *parts)
