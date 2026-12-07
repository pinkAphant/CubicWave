"""Chunky Kolmo 65% mechanical desktop keyboard."""
import sand3d as s3d

CHARCOAL = ("aluminium", "#30343B")
OFF_WHITE = ("plastic", "#ECE7DC")
SLATE = ("plastic", "#6B727D")
ORANGE = ("plastic", "#E6642E")


def build():
    base = s3d.at(
        s3d.material(s3d.box("keyboard_case_base", 330, 126, 26), *CHARCOAL),
        z=0,
    )
    parts = [base]

    # 4 upper rows of off-white & slate keycap bars
    for row in range(4):
        z_row = 20 + row * 2
        y_row = -22 + row * 22
        if row == 3:
            # Esc key in safety orange on top-left
            esc = s3d.at(
                s3d.material(s3d.box("esc_key_orange", 20, 18, 12), *ORANGE),
                x=-144,
                y=y_row,
                z=z_row,
            )
            bar = s3d.at(
                s3d.material(s3d.box("key_row_top", 276, 18, 12), *OFF_WHITE),
                x=14,
                y=y_row,
                z=z_row,
            )
            parts.extend([esc, bar])
        elif row == 1:
            bar = s3d.at(
                s3d.material(s3d.box("key_row_home", 230, 18, 12), *OFF_WHITE),
                x=-38,
                y=y_row,
                z=z_row,
            )
            enter = s3d.at(
                s3d.material(s3d.box("enter_key_orange", 42, 18, 12), *ORANGE),
                x=108,
                y=y_row,
                z=z_row,
            )
            nav = s3d.at(
                s3d.material(s3d.box("nav_key_home", 20, 18, 12), *SLATE),
                x=144,
                y=y_row,
                z=z_row,
            )
            parts.extend([bar, enter, nav])
        else:
            bar = s3d.at(
                s3d.material(s3d.box(f"key_row_{row}", 260, 18, 12), *OFF_WHITE),
                x=-22,
                y=y_row,
                z=z_row,
            )
            mod = s3d.at(
                s3d.material(s3d.box(f"key_mod_{row}", 42, 18, 12), *SLATE),
                x=134,
                y=y_row,
                z=z_row,
            )
            parts.extend([bar, mod])

    # Bottom row (spacebar + modifiers)
    mod_l = s3d.at(
        s3d.material(s3d.box("bottom_mod_left", 66, 18, 12), *SLATE),
        x=-120,
        y=-44,
        z=15,
    )
    space = s3d.at(
        s3d.material(s3d.box("spacebar", 122, 18, 12), *OFF_WHITE),
        x=-18,
        y=-44,
        z=15,
    )
    mod_r = s3d.at(
        s3d.material(s3d.box("bottom_mod_right", 96, 18, 12), *SLATE),
        x=104,
        y=-44,
        z=15,
    )
    parts.extend([mod_l, space, mod_r])

    return s3d.assembly("tech_keyboard_mechanical", *parts)
