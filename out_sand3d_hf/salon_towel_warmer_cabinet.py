"""Countertop barbershop hot-towel warmer steamer cabinet."""
import sand3d as s3d

WHITE = ("painted_metal", "#F0F2EC")
CHROME = ("chrome", "#D2D7DC")
TOWEL = ("fabric", "#F6F6F2")
GLASS = ("glass", "#8FB8C8")
LED = ("light", "#FF4D4D")
DARK = ("plastic", "#26292E")


def build():
    parts = []

    # Hollowed white cabinet (450 x 304 x 360)
    bot_wall = s3d.at(
        s3d.material(s3d.box("warmer_bottom_wall", 450, 304, 24), *WHITE),
        x=0,
        y=12,
        z=0,
    )
    top_wall = s3d.at(
        s3d.material(s3d.box("warmer_top_wall", 450, 304, 24), *WHITE),
        x=0,
        y=12,
        z=336,
    )
    back_wall = s3d.at(
        s3d.material(s3d.box("warmer_back_wall", 450, 24, 312), *WHITE),
        x=0,
        y=152,
        z=24,
    )
    left_wall = s3d.at(
        s3d.material(s3d.box("warmer_left_wall", 24, 286, 312), *WHITE),
        x=-213,
        y=3,
        z=24,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("warmer_right_wall", 24, 286, 312), *WHITE),
        x=213,
        y=3,
        z=24,
    )
    parts.extend([bot_wall, top_wall, back_wall, left_wall, right_wall])

    # Two chrome wire shelves with rolled white hot towel cylinders
    for s_idx, sz in enumerate((110, 220)):
        shelf = s3d.at(
            s3d.material(s3d.box(f"chrome_wire_shelf_{s_idx}", 402, 260, 12), *CHROME),
            x=0,
            y=10,
            z=sz,
        )
        parts.append(shelf)
        with s3d.facets(8):
            for t_idx, tx in enumerate((-120, 0, 120)):
                towel = s3d.at(
                    s3d.material(s3d.cylinder(f"hot_towel_{s_idx}_{t_idx}", 58, 190), *TOWEL),
                    x=tx,
                    y=-85,
                    z=sz + 12,
                    rx=-90,
                )
                parts.append(towel)

    # Framed front door with tinted glass window
    door_top = s3d.at(
        s3d.material(s3d.box("door_frame_top", 446, 26, 44), *WHITE),
        x=0,
        y=-152,
        z=314,
    )
    door_bot = s3d.at(
        s3d.material(s3d.box("door_frame_bot", 446, 26, 44), *WHITE),
        x=0,
        y=-152,
        z=2,
    )
    door_l = s3d.at(
        s3d.material(s3d.box("door_frame_left", 44, 26, 268), *WHITE),
        x=-201,
        y=-152,
        z=46,
    )
    door_r = s3d.at(
        s3d.material(s3d.box("door_frame_right", 44, 26, 268), *WHITE),
        x=201,
        y=-152,
        z=46,
    )
    door_glass = s3d.at(
        s3d.material(s3d.box("door_tinted_glass", 358, 10, 268), *GLASS),
        x=0,
        y=-152,
        z=46,
    )
    door_handle = s3d.at(
        s3d.material(s3d.box("door_pull_handle", 18, 16, 76), *CHROME),
        x=-190,
        y=-168,
        z=142,
    )
    pwr_led = s3d.at(
        s3d.material(s3d.box("power_indicator_led", 12, 12, 12), *LED),
        x=160,
        y=-164,
        z=18,
    )
    door_group = s3d.group(
        "warmer_door_group",
        door_top,
        door_bot,
        door_l,
        door_r,
        door_glass,
        door_handle,
        pwr_led,
    )

    door_joint = s3d.joint(
        "warmer_door",
        door_group,
        on=s3d.bbox(right_wall, "+X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )

    return s3d.assembly("salon_towel_warmer_cabinet", *parts, door_joint)
