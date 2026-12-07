"""Wall-mounted heavy locked steel pharmacy controlled-substance safe."""
import sand3d as s3d

SAFE_WHITE = ("painted_metal", "#E2E6E2")
STEEL = ("brushed_steel", "#B8C0C6")
CHROME = ("chrome", "#D6DBE0")
KEYPAD = ("plastic", "#24282E")
CARTON = ("plastic", "#F4F2EC")


def build():
    parts = []

    # Armored wall box hollowed inside (720 x 284 x 920)
    bot_wall = s3d.at(
        s3d.material(s3d.box("safe_bottom_wall", 720, 284, 32), *SAFE_WHITE),
        x=0,
        y=12,
        z=0,
    )
    top_wall = s3d.at(
        s3d.material(s3d.box("safe_top_wall", 720, 284, 32), *SAFE_WHITE),
        x=0,
        y=12,
        z=888,
    )
    back_wall = s3d.at(
        s3d.material(s3d.box("safe_back_wall", 712, 32, 856), *SAFE_WHITE),
        x=0,
        y=138,
        z=32,
    )
    left_wall = s3d.at(
        s3d.material(s3d.box("safe_left_wall", 32, 268, 856), *SAFE_WHITE),
        x=-344,
        y=4,
        z=32,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("safe_right_wall", 32, 268, 856), *SAFE_WHITE),
        x=344,
        y=4,
        z=32,
    )
    parts.extend([bot_wall, top_wall, back_wall, left_wall, right_wall])

    # 3 brushed-steel shelves holding sealed medicine cartons
    for idx, sz in enumerate((240, 460, 680)):
        shelf = s3d.at(
            s3d.material(s3d.box(f"steel_shelf_{idx}", 656, 250, 18), *STEEL),
            x=0,
            y=12,
            z=sz,
        )
        carton_a = s3d.at(
            s3d.material(s3d.box(f"med_carton_a_{idx}", 140, 90, 110), *CARTON),
            x=-160,
            y=20,
            z=sz + 18,
        )
        carton_b = s3d.at(
            s3d.material(s3d.box(f"med_carton_b_{idx}", 160, 90, 90), *CARTON),
            x=120,
            y=20,
            z=sz + 18,
        )
        parts.extend([shelf, carton_a, carton_b])

    # Twin heavy steel doors
    door_l_panel = s3d.at(
        s3d.material(s3d.box("safe_door_panel_l", 356, 34, 916), *SAFE_WHITE),
        x=-180,
        y=-148,
        z=2,
    )
    handle_l = s3d.at(
        s3d.material(s3d.box("chrome_turn_handle_l", 20, 22, 84), *CHROME),
        x=-36,
        y=-174,
        z=420,
    )
    door_l_group = s3d.group("safe_door_l_group", door_l_panel, handle_l)

    door_r_panel = s3d.at(
        s3d.material(s3d.box("safe_door_panel_r", 356, 34, 916), *SAFE_WHITE),
        x=180,
        y=-148,
        z=2,
    )
    keypad = s3d.at(
        s3d.material(s3d.box("electronic_keypad_bezel", 86, 16, 120), *KEYPAD),
        x=96,
        y=-170,
        z=460,
    )
    handle_r = s3d.at(
        s3d.material(s3d.box("chrome_turn_handle_r", 20, 22, 84), *CHROME),
        x=36,
        y=-174,
        z=420,
    )
    door_r_group = s3d.group("safe_door_r_group", door_r_panel, keypad, handle_r)

    joint_l = s3d.joint(
        "safe_door_l",
        door_l_group,
        on=s3d.bbox(left_wall, "-X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )
    joint_r = s3d.joint(
        "safe_door_r",
        door_r_group,
        on=s3d.bbox(right_wall, "+X-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 105),
    )

    return s3d.assembly("pharma_narcotics_safe_cabinet", *parts, joint_l, joint_r)
