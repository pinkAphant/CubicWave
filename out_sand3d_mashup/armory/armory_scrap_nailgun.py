"""Stylized wasteland pneumatic scrap nailgun game prop with side air canister."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E3A71E")
RUST = ("painted_metal", "#8B4228")
STEEL = ("steel", "#353B42")
GUNMETAL = ("brushed_steel", "#68727D")
RED = ("painted_metal", "#C73228")
BRASS = ("brass", "#D2A23C")
RUBBER = ("rubber", "#202328")


def build():
    parts = []

    # Angled nail-strip magazine + grip foot seated squarely at z=0
    mag_foot = s3d.at(
        s3d.material(s3d.box("nailgun_mag_foot", 32, 168, 14), *STEEL),
        y=-36,
        z=0,
    )
    mag_track = s3d.at(
        s3d.material(s3d.box("nailgun_mag_track", 26, 210, 46), *GUNMETAL),
        y=-62,
        z=48,
        rx=-24,
    )
    grip = s3d.at(
        s3d.material(s3d.box("nailgun_grip", 34, 44, 108), *RUBBER),
        y=82,
        z=12,
        rx=-10,
    )
    grip_base = s3d.at(
        s3d.material(s3d.box("nailgun_grip_base", 36, 50, 12), *STEEL),
        y=88,
        z=0,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("nailgun_trigger", 10, 16, 26), *RED),
        y=46,
        z=88,
        rx=16,
    )
    parts.extend([mag_foot, mag_track, grip, grip_base, trigger])

    # Chunky industrial yellow pneumatic body + rust patch armor + top handle
    body = s3d.at(
        s3d.material(s3d.box("nailgun_body", 64, 248, 86), *YELLOW),
        y=-8,
        z=116,
    )
    rust_plate = s3d.at(
        s3d.material(s3d.box("nailgun_rust_plate", 68, 96, 48), *RUST),
        y=20,
        z=136,
    )
    handle_rear = s3d.at(
        s3d.material(s3d.box("nailgun_handle_rear", 24, 24, 34), *STEEL),
        y=72,
        z=200,
    )
    handle_front = s3d.at(
        s3d.material(s3d.box("nailgun_handle_front", 24, 24, 34), *STEEL),
        y=-78,
        z=200,
    )
    handle_bar = s3d.at(
        s3d.material(s3d.box("nailgun_handle_bar", 26, 174, 18), *RUBBER),
        y=-3,
        z=226,
    )
    parts.extend([body, rust_plate, handle_rear, handle_front, handle_bar])

    # Side-mounted red pressurized air canister + brass gauge dial
    with s3d.facets(10):
        air_tank = s3d.at(
            s3d.material(s3d.cylinder("nailgun_air_tank", 56, 176), *RED),
            x=-58,
            y=78,
            z=156,
            rx=90,
        )
        tank_cap = s3d.at(
            s3d.material(s3d.cylinder("nailgun_tank_cap", 34, 24), *BRASS),
            x=-58,
            y=92,
            z=156,
            rx=90,
        )
        gauge = s3d.at(
            s3d.material(s3d.cylinder("nailgun_gauge_dial", 28, 12), *BRASS),
            x=34,
            y=48,
            z=172,
            ry=90,
        )
    tank_strap = s3d.at(
        s3d.material(s3d.box("nailgun_tank_strap", 34, 24, 24), *STEEL),
        x=-36,
        y=-10,
        z=144,
    )
    parts.extend([air_tank, tank_cap, gauge, tank_strap])

    # Front nose housing + spring-loaded safety contact yoke on prismatic joint
    nose_block = s3d.at(
        s3d.material(s3d.box("nailgun_nose_block", 44, 66, 62), *STEEL),
        y=-160,
        z=126,
    )
    with s3d.facets(8):
        muzzle_port = s3d.at(
            s3d.material(s3d.tube("nailgun_muzzle_port", 24, 14, 62), *GUNMETAL),
            y=-190,
            z=154,
            rx=90,
        )
    parts.extend([nose_block, muzzle_port])

    rod_l = s3d.at(
        s3d.material(s3d.box("nailgun_bumper_rod_l", 10, 74, 10), *GUNMETAL),
        x=-18,
        y=-224,
        z=150,
    )
    rod_r = s3d.at(
        s3d.material(s3d.box("nailgun_bumper_rod_r", 10, 74, 10), *GUNMETAL),
        x=18,
        y=-224,
        z=150,
    )
    tip_yoke = s3d.at(
        s3d.material(s3d.box("nailgun_safety_tip", 48, 14, 34), *RED),
        y=-262,
        z=138,
    )
    nose_group = s3d.group("nailgun_nose_group", rod_l, rod_r, tip_yoke)
    parts.append(
        s3d.joint(
            "nose_slide",
            nose_group,
            on=s3d.bbox(nose_block, "-Y"),
            kind="prismatic",
            axis="+Y",
            range=(0, 28),
        )
    )

    return s3d.assembly("armory_scrap_nailgun", *parts)
