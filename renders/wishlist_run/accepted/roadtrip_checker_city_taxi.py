"""Classic urban yellow taxi sedan with checker strip and roof sign."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E4B424")
CHECKER = ("painted_metal", "#222528")
GLASS = ("glass", "#243848")
CHROME = ("chrome", "#CFD6DC")
TIRE = ("rubber", "#1E2024")
STEEL = ("steel", "#34383E")
SIGN_LIGHT = ("light", "#FFE88A")

WHEEL_D = 640
WHEEL_R = WHEEL_D // 2


def _hull_section(w_bot, w_top, z_bot, z_top):
    return s3d.at(
        s3d.rect(w_bot, 4560),
        z=z_bot,
    )


def build():
    parts = []
    # Lower sedan body (z = 220..820)
    lower_body = s3d.at(
        s3d.material(s3d.box("taxi_lower_body", 1820, 4560, 600), *YELLOW),
        z=220,
    )
    # Hood & trunk deck (z = 820..880)
    hood = s3d.at(
        s3d.material(s3d.box("taxi_hood_trunk", 1780, 4520, 60), *YELLOW),
        z=820,
    )
    # Cabin greenhouse (z = 880..1420)
    cabin = s3d.at(
        s3d.material(s3d.box("taxi_cabin", 1640, 2100, 540), *GLASS),
        y=-120,
        z=880,
    )
    roof = s3d.at(
        s3d.material(s3d.box("taxi_roof", 1680, 2160, 60), *YELLOW),
        y=-120,
        z=1420,
    )
    parts.extend([lower_body, hood, cabin, roof])

    # Black checker side strip (z = 520..680)
    for side, sx in [("left", -916), ("right", 916)]:
        strip = s3d.at(
            s3d.material(s3d.box(f"checker_strip_{side}", 12, 2400, 160), *CHECKER),
            x=sx,
            y=-100,
            z=520,
        )
        parts.append(strip)

    # Chrome bumpers
    front_bmp = s3d.at(
        s3d.material(s3d.box("front_bumper", 1860, 120, 140), *CHROME),
        y=-2260,
        z=260,
    )
    rear_bmp = s3d.at(
        s3d.material(s3d.box("rear_bumper", 1860, 120, 140), *CHROME),
        y=2260,
        z=260,
    )
    parts.extend([front_bmp, rear_bmp])

    # Glowing roof taxi sign (z = 1480)
    sign_box = s3d.at(
        s3d.material(s3d.box("roof_taxi_sign", 480, 240, 120), *SIGN_LIGHT),
        y=-120,
        z=1480,
    )
    parts.append(sign_box)

    # 4 wheels on steelie rims (facets(14))
    with s3d.facets(14):
        for fx, tx, tag in [(-1, -1, "fl"), (1, -1, "fr"), (-1, 1, "rl"), (1, 1, "rr")]:
            tire = s3d.at(
                s3d.material(s3d.cylinder(f"tire_{tag}", WHEEL_D, 220), *TIRE),
                x=fx * 810,
                y=tx * 1420,
                z=WHEEL_R,
                ry=90,
            )
            rim = s3d.at(
                s3d.material(s3d.cylinder(f"rim_{tag}", 360, 240), *STEEL),
                x=fx * 805,
                y=tx * 1420,
                z=WHEEL_R,
                ry=90,
            )
            parts.extend([tire, rim])

    # Hinged driver-side front door (door_l_hinge)
    door_panel = s3d.at(
        s3d.material(s3d.box("driver_door_panel", 40, 960, 620), *YELLOW),
        x=-900,
        y=-560,
        z=240,
    )
    door_win = s3d.at(
        s3d.material(s3d.box("driver_door_window", 30, 880, 420), *GLASS),
        x=-895,
        y=-560,
        z=860,
    )
    door_grp = s3d.group("driver_door_group", door_panel, door_win)
    door_joint = s3d.joint(
        "door_l_hinge",
        door_grp,
        on=s3d.bbox(lower_body, "-X-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 95),
    )
    parts.append(door_joint)

    return s3d.assembly("roadtrip_checker_city_taxi", *parts)
