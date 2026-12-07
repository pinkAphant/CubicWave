"""Modern 900mm brushed_steel French-door refrigerator with freezer drawer."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C6")
CHROME = ("chrome", "#D8DFE5")
GLASS = ("glass", "#D0E6F2")
LED = ("light", "#E6F4FF")
DARK = ("plastic", "#24282E")


def build():
    parts = []

    # Hollowed brushed_steel cabinet (900 x 700 x 1820 at y=+40)
    bot_wall = s3d.at(
        s3d.material(s3d.box("fridge_bot_wall", 900, 700, 80), *STEEL),
        x=0,
        y=40,
        z=0,
    )
    mid_divider = s3d.at(
        s3d.material(s3d.box("fridge_mid_divider", 840, 660, 40), *STEEL),
        x=0,
        y=50,
        z=600,
    )
    top_wall = s3d.at(
        s3d.material(s3d.box("fridge_top_wall", 900, 700, 60), *STEEL),
        x=0,
        y=40,
        z=1760,
    )
    back_wall = s3d.at(
        s3d.material(s3d.box("fridge_back_wall", 892, 40, 1680), *STEEL),
        x=0,
        y=366,
        z=80,
    )
    left_wall = s3d.at(
        s3d.material(s3d.box("fridge_left_wall", 40, 660, 1680), *STEEL),
        x=-430,
        y=20,
        z=80,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("fridge_right_wall", 40, 660, 1680), *STEEL),
        x=430,
        y=20,
        z=80,
    )
    led_strip = s3d.at(
        s3d.material(s3d.box("interior_led_strip", 760, 24, 14), *LED),
        x=0,
        y=0,
        z=1746,
    )
    parts.extend([bot_wall, mid_divider, top_wall, back_wall, left_wall, right_wall, led_strip])

    # 3 interior glass shelves
    for idx, sz in enumerate((880, 1180, 1480)):
        shelf = s3d.at(
            s3d.material(s3d.box(f"fridge_glass_shelf_{idx}", 836, 560, 14), *GLASS),
            x=0,
            y=40,
            z=sz,
        )
        parts.append(shelf)

    # Left French door with carved ice/water dispenser alcove
    dl_panel = s3d.at(
        s3d.material(s3d.box("fridge_door_panel_l", 444, 56, 1150), *STEEL),
        x=-224,
        y=-338,
        z=644,
    )
    dl_alcove = s3d.at(
        s3d.material(s3d.box("water_dispenser_alcove", 170, 16, 240), *DARK),
        x=-224,
        y=-362,
        z=1120,
    )
    dl_handle = s3d.at(
        s3d.material(s3d.box("door_handle_l", 24, 28, 560), *CHROME),
        x=-34,
        y=-376,
        z=960,
    )
    dl_group = s3d.group("door_l_group", dl_panel, dl_alcove, dl_handle)

    # Right French door
    dr_panel = s3d.at(
        s3d.material(s3d.box("fridge_door_panel_r", 444, 56, 1150), *STEEL),
        x=224,
        y=-338,
        z=644,
    )
    dr_handle = s3d.at(
        s3d.material(s3d.box("door_handle_r", 24, 28, 560), *CHROME),
        x=34,
        y=-376,
        z=960,
    )
    dr_group = s3d.group("door_r_group", dr_panel, dr_handle)

    # Sliding bottom freezer drawer
    fz_bin = s3d.at(
        s3d.material(s3d.box("freezer_basket_bin", 800, 580, 440), *DARK),
        x=0,
        y=10,
        z=90,
    )
    fz_face = s3d.at(
        s3d.material(s3d.box("freezer_drawer_face", 892, 56, 512), *STEEL),
        x=0,
        y=-338,
        z=84,
    )
    fz_handle = s3d.at(
        s3d.material(s3d.box("freezer_drawer_handle", 560, 28, 24), *CHROME),
        x=0,
        y=-376,
        z=520,
    )
    fz_group = s3d.group("freezer_drawer_group", fz_bin, fz_face, fz_handle)

    j_dl = s3d.joint(
        "door_l",
        dl_group,
        on=s3d.bbox(left_wall, "-X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 110),
    )
    j_dr = s3d.joint(
        "door_r",
        dr_group,
        on=s3d.bbox(right_wall, "+X-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 110),
    )
    j_fz = s3d.joint(
        "freezer_drawer",
        fz_group,
        on=s3d.bbox(back_wall, "-Y-Z"),
        kind="prismatic",
        axis="-Y",
        range=(0, 480),
    )

    return s3d.assembly("fridge_french_door_steel", *parts, j_dl, j_dr, j_fz)
