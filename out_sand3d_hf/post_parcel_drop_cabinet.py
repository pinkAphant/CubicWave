"""Indoor postal parcel and stamped-letter drop chute cabinet."""
import sand3d as s3d

POST_BLUE = ("painted_metal", "#224B8E")
RED = ("painted_metal", "#C9332B")
WHITE = ("painted_metal", "#F2F4F8")
STEEL = ("brushed_steel", "#C0C7CE")
DARK = ("steel", "#282C32")


def build():
    # Hollowed heavy steel body (680 x 592 x 1340)
    bot_wall = s3d.at(
        s3d.material(s3d.box("cabinet_bottom", 680, 592, 36), *POST_BLUE),
        x=0,
        y=0,
        z=0,
    )
    top_wall = s3d.at(
        s3d.material(s3d.box("cabinet_top", 680, 592, 44), *POST_BLUE),
        x=0,
        y=0,
        z=1296,
    )
    left_wall = s3d.at(
        s3d.material(s3d.box("cabinet_left_wall", 36, 592, 1260), *POST_BLUE),
        x=-322,
        y=0,
        z=36,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("cabinet_right_wall", 36, 592, 1260), *POST_BLUE),
        x=322,
        y=0,
        z=36,
    )
    front_lower = s3d.at(
        s3d.material(s3d.box("cabinet_front_lower", 608, 32, 860), *POST_BLUE),
        x=0,
        y=-280,
        z=36,
    )
    front_top_hdr = s3d.at(
        s3d.material(s3d.box("cabinet_front_header", 608, 32, 120), *POST_BLUE),
        x=0,
        y=-280,
        z=1176,
    )
    stripe_red = s3d.at(
        s3d.material(s3d.box("postal_red_stripe", 680, 12, 34), *RED),
        x=0,
        y=-300,
        z=780,
    )
    stripe_white = s3d.at(
        s3d.material(s3d.box("postal_white_stripe", 680, 12, 24), *WHITE),
        x=0,
        y=-300,
        z=752,
    )
    parts = [bot_wall, top_wall, left_wall, right_wall, front_lower, front_top_hdr, stripe_red, stripe_white]

    # Top-front pull-down brushed_steel mail hopper chute
    hopper_flap = s3d.at(
        s3d.material(s3d.box("parcel_hopper_panel", 580, 32, 276), *STEEL),
        x=0,
        y=-292,
        z=898,
    )
    hopper_handle = s3d.at(
        s3d.material(s3d.box("hopper_pull_handle", 220, 20, 22), *DARK),
        x=0,
        y=-316,
        z=1120,
    )
    hopper_group = s3d.group("parcel_hopper_group", hopper_flap, hopper_handle)
    hopper_joint = s3d.joint(
        "parcel_hopper_flap",
        hopper_group,
        on=s3d.bbox(front_lower, "-Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 65),
    )

    # Rear hinged clerk retrieval door
    clerk_door = s3d.at(
        s3d.material(s3d.box("clerk_retrieval_door", 604, 32, 1252), *POST_BLUE),
        x=0,
        y=284,
        z=40,
    )
    clerk_lock = s3d.at(
        s3d.material(s3d.box("clerk_door_lock", 26, 20, 64), *STEEL),
        x=-240,
        y=306,
        z=680,
    )
    clerk_group = s3d.group("clerk_door_group", clerk_door, clerk_lock)
    clerk_joint = s3d.joint(
        "clerk_access_door",
        clerk_group,
        on=s3d.bbox(right_wall, "+X+Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )

    return s3d.assembly("post_parcel_drop_cabinet", *parts, hopper_joint, clerk_joint)
