"""1950s retro rounded-corner pastel-mint refrigerator."""
import sand3d as s3d

MINT = ("glossy_plastic", "#A8D2C4")
CHROME = ("chrome", "#D5DCE2")
WHITE = ("plastic", "#F2F4F6")


def build():
    parts = []

    # 4 short chrome feet at z=0..40
    for ix, fx in enumerate((-290, 290)):
        for iy, fy in enumerate((-240, 260)):
            foot = s3d.at(
                s3d.material(s3d.box(f"chrome_foot_{ix}_{iy}", 44, 44, 42), *CHROME),
                x=fx,
                y=fy,
                z=0,
            )
            parts.append(foot)

    # Hollowed mint casing (720 x 630 x 1700 at z=40..1740, y=+45)
    bot_wall = s3d.at(
        s3d.material(s3d.box("fridge_bot_wall", 720, 630, 50), *MINT),
        x=0,
        y=45,
        z=40,
    )
    top_wall = s3d.at(
        s3d.material(s3d.box("fridge_top_wall", 720, 630, 60), *MINT),
        x=0,
        y=45,
        z=1680,
    )
    back_wall = s3d.at(
        s3d.material(s3d.box("fridge_back_wall", 712, 46, 1590), *MINT),
        x=0,
        y=333,
        z=90,
    )
    left_wall = s3d.at(
        s3d.material(s3d.box("fridge_left_wall", 46, 584, 1590), *MINT),
        x=-337,
        y=22,
        z=90,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("fridge_right_wall", 46, 584, 1590), *MINT),
        x=337,
        y=22,
        z=90,
    )
    freezer_box = s3d.at(
        s3d.material(s3d.box("upper_freezer_box", 644, 500, 24), *WHITE),
        x=0,
        y=30,
        z=1380,
    )
    parts.extend([bot_wall, top_wall, back_wall, left_wall, right_wall, freezer_box])

    for idx, sz in enumerate((420, 740, 1060)):
        shelf = s3d.at(
            s3d.material(s3d.box(f"wire_shelf_{idx}", 644, 480, 14), *CHROME),
            x=0,
            y=30,
            z=sz,
        )
        parts.append(shelf)

    # Thick pillow-domed single full-height door with chrome latch handle
    door_panel = s3d.at(
        s3d.material(s3d.box("retro_fridge_door", 712, 64, 1684), *MINT),
        x=0,
        y=-302,
        z=48,
    )
    latch_handle = s3d.at(
        s3d.material(s3d.box("chrome_latch_handle", 160, 30, 32), *CHROME),
        x=220,
        y=-345,
        z=960,
    )
    door_group = s3d.group("retro_door_group", door_panel, latch_handle)

    door_joint = s3d.joint(
        "fridge_door",
        door_group,
        on=s3d.bbox(left_wall, "-X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 110),
    )

    return s3d.assembly("fridge_retro_mint_rounded", *parts, door_joint)
