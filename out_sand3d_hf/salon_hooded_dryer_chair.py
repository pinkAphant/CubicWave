"""Vintage salon hooded hair-dryer chair with articulated dome hood."""
import sand3d as s3d

PINK = ("leather", "#E09AA8")
CHROME = ("chrome", "#D2D7DC")
CREAM = ("painted_metal", "#ECE6DA")
HOOD_WHITE = ("glossy_plastic", "#F2EAE0")
SMOKED = ("glass", "#4A525D")


def build():
    parts = []

    # Chrome tubular chair frame
    for side, sx in (("left", -296), ("right", 296)):
        skid = s3d.at(
            s3d.material(s3d.box(f"chair_skid_{side}", 32, 540, 28), *CHROME),
            x=sx,
            y=-190,
            z=0,
        )
        leg_front = s3d.at(
            s3d.material(s3d.box(f"chair_leg_front_{side}", 32, 32, 620), *CHROME),
            x=sx,
            y=-430,
            z=28,
        )
        leg_rear = s3d.at(
            s3d.material(s3d.box(f"chair_leg_rear_{side}", 32, 32, 620), *CHROME),
            x=sx,
            y=50,
            z=28,
        )
        armrest = s3d.at(
            s3d.material(s3d.box(f"padded_armrest_{side}", 66, 510, 56), *PINK),
            x=sx,
            y=-190,
            z=648,
        )
        parts.extend([skid, leg_front, leg_rear, armrest])

    # Seat cushion and backrest
    seat = s3d.at(
        s3d.material(s3d.box("chair_seat_cushion", 588, 500, 110), *PINK),
        x=0,
        y=-180,
        z=420,
    )
    backrest = s3d.at(
        s3d.material(s3d.box("chair_backrest", 588, 110, 420), *PINK),
        x=0,
        y=30,
        z=530,
    )
    parts.extend([seat, backrest])

    # Rear dryer stanchion column + floor tie-bar connecting chair skids
    tie_bar = s3d.at(
        s3d.material(s3d.box("stanchion_tie_bar", 610, 140, 24), *CHROME),
        x=0,
        y=80,
        z=4,
    )
    stanchion_foot = s3d.at(
        s3d.material(s3d.box("dryer_stanchion_foot", 360, 380, 36), *CREAM),
        x=0,
        y=290,
        z=0,
    )
    stanchion_col = s3d.at(
        s3d.material(s3d.box("dryer_stanchion_column", 86, 86, 1290), *CREAM),
        x=0,
        y=400,
        z=36,
    )
    parts.extend([tie_bar, stanchion_foot, stanchion_col])

    # Articulated hair-dryer hood + visor
    hood_arm = s3d.at(
        s3d.material(s3d.box("dryer_support_arm", 64, 340, 48), *CREAM),
        x=0,
        y=220,
        z=1280,
    )
    with s3d.facets(14):
        hood_cone = s3d.at(
            s3d.material(s3d.cone("dryer_hood_body", 360, 240, d2=260), *HOOD_WHITE),
            x=0,
            y=40,
            z=1170,
            rx=-18,
        )
        hood_cap = s3d.at(
            s3d.material(s3d.dome("dryer_hood_cap", 260, 80), *HOOD_WHITE),
            x=0,
            y=112,
            z=1398,
            rx=-18,
        )
        visor = s3d.at(
            s3d.material(s3d.cylinder("smoked_glass_visor", 356, 70), *SMOKED),
            x=0,
            y=24,
            z=1120,
            rx=-18,
        )
    hood_group = s3d.group("dryer_hood_group", hood_arm, hood_cone, hood_cap, visor)

    hood_joint = s3d.joint(
        "dryer_hood_tilt",
        hood_group,
        on=s3d.bbox(stanchion_col, "-Y+Z"),
        kind="revolute",
        axis="X",
        range=(-30, 45),
    )

    return s3d.assembly("salon_hooded_dryer_chair", *parts, hood_joint)
