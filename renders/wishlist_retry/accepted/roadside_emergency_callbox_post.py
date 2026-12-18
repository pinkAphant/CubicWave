"""Highway emergency SOS callbox pole with hinged phone door and solar cap."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E4B424")
DARK_STEEL = ("steel", "#2B3038")
BEACON_BLUE = ("light", "#3888FF")
SOLAR = ("glass", "#1E3A68")
PHONE_BLACK = ("plastic", "#14161A")

WIDTH = 420
DEPTH = 380
HEIGHT = 2140


def build():
    parts = []

    # Base flange & lower pedestal (z = 0..140)
    base_plate = s3d.at(
        s3d.material(s3d.box("base_flange", WIDTH, DEPTH, 40), *YELLOW),
        z=0,
    )
    lower_box = s3d.at(
        s3d.material(s3d.box("lower_pedestal", 340, 300, 180), *YELLOW),
        z=40,
    )
    parts.extend([base_plate, lower_box])

    # Main callbox housing (z = 220..1720)
    housing = s3d.at(
        s3d.material(s3d.box("callbox_housing", 360, 320, 1500), *YELLOW),
        z=220,
    )
    parts.append(housing)

    # Hinged phone door on front (-Y)
    door_panel = s3d.at(
        s3d.material(s3d.box("phone_door_panel", 280, 24, 520), *YELLOW),
        y=-168,
        z=860,
    )
    door_trim = s3d.at(
        s3d.material(s3d.box("door_recess_trim", 240, 12, 440), *DARK_STEEL),
        y=-176,
        z=900,
    )
    door_group = s3d.group("callbox_door_group", door_panel, door_trim)
    s3d.joint(
        "door_hinge",
        door_group,
        on=s3d.bbox(housing, "-Y-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 105),
    )
    parts.append(door_group)

    # Top beacon (z = 1720..1840)
    with s3d.facets(10):
        beacon = s3d.at(
            s3d.material(s3d.cylinder("sos_beacon", 220, 120), *BEACON_BLUE),
            z=1720,
        )
        parts.append(beacon)

    # Solar panel cap (z = 1840..2140)
    cap_post = s3d.at(
        s3d.material(s3d.box("solar_cap_post", 60, 60, 160), *DARK_STEEL),
        z=1840,
    )
    solar_cap = s3d.at(
        s3d.material(s3d.box("solar_panel_cap", 420, 380, 140), *SOLAR),
        z=2000,
    )
    parts.extend([cap_post, solar_cap])

    return s3d.assembly("roadside_emergency_callbox_post", *parts)
