"""Modular 900x900mm L-corner kitchen base cabinet with lazy-susan."""
import sand3d as s3d

BIRCH = ("birch", "#EAE4D8")
OAK = ("oak", "#A67948")
CHROME = ("chrome", "#D2D7DC")


def _l_poly(inset=0):
    return s3d.poly([
        (-450 + inset, 450 - inset),
        (450 - inset, 450 - inset),
        (450 - inset, -450 + inset),
        (-150 + inset, -450 + inset),
        (-150 + inset, -150 + inset),
        (-450 + inset, -150 + inset),
    ])


def build():
    parts = []

    toe_kick = s3d.at(
        s3d.material(s3d.extrude("corner_toe_kick", _l_poly(20), 100), *BIRCH),
        z=0,
    )
    bot_deck = s3d.at(
        s3d.material(s3d.extrude("corner_bot_deck", _l_poly(), 24), *BIRCH),
        z=100,
    )
    back_y = s3d.at(
        s3d.material(s3d.box("corner_back_y", 892, 24, 736), *BIRCH),
        x=0,
        y=434,
        z=124,
    )
    back_x = s3d.at(
        s3d.material(s3d.box("corner_back_x", 24, 860, 736), *BIRCH),
        x=434,
        y=-12,
        z=124,
    )
    end_l = s3d.at(
        s3d.material(s3d.box("corner_end_left", 24, 592, 736), *BIRCH),
        x=-438,
        y=146,
        z=124,
    )
    end_r = s3d.at(
        s3d.material(s3d.box("corner_end_right", 592, 24, 736), *BIRCH),
        x=146,
        y=-438,
        z=124,
    )
    oak_top = s3d.at(
        s3d.material(s3d.extrude("l_oak_countertop", _l_poly(), 40), *OAK),
        z=860,
    )
    parts.extend([toe_kick, bot_deck, back_y, back_x, end_l, end_r, oak_top])

    # Two 12-facet circular lazy-susan trays inside hollow corner
    with s3d.facets(12):
        spindle = s3d.at(
            s3d.material(s3d.cylinder("lazy_susan_spindle", 28, 736), *CHROME),
            x=130,
            y=130,
            z=124,
        )
        tray_1 = s3d.at(
            s3d.material(s3d.cylinder("lazy_susan_tray_1", 560, 22), *BIRCH),
            x=130,
            y=130,
            z=160,
        )
        tray_2 = s3d.at(
            s3d.material(s3d.cylinder("lazy_susan_tray_2", 560, 22), *BIRCH),
            x=130,
            y=130,
            z=490,
        )
        parts.extend([spindle, tray_1, tray_2])

    # Two 280mm inner corner doors
    door_l_panel = s3d.at(
        s3d.material(s3d.box("corner_door_l_panel", 290, 24, 740), *BIRCH),
        x=-300,
        y=-158,
        z=110,
    )
    door_l_knob = s3d.at(
        s3d.material(s3d.box("corner_door_l_knob", 18, 18, 40), *CHROME),
        x=-190,
        y=-178,
        z=760,
    )
    door_l = s3d.group("corner_door_l_group", door_l_panel, door_l_knob)

    door_r_panel = s3d.at(
        s3d.material(s3d.box("corner_door_r_panel", 24, 290, 740), *BIRCH),
        x=-158,
        y=-300,
        z=110,
    )
    door_r_knob = s3d.at(
        s3d.material(s3d.box("corner_door_r_knob", 18, 18, 40), *CHROME),
        x=-178,
        y=-190,
        z=760,
    )
    door_r = s3d.group("corner_door_r_group", door_r_panel, door_r_knob)

    j_l = s3d.joint(
        "door_l",
        door_l,
        on=s3d.bbox(end_l, "-X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 110),
    )
    j_r = s3d.joint(
        "door_r",
        door_r,
        on=s3d.bbox(end_r, "-X-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 110),
    )

    return s3d.assembly("kcab_base_corner_900_l", *parts, j_l, j_r)
