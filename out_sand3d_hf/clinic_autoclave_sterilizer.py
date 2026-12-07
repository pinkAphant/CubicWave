"""Countertop brushed_steel clinic steam autoclave sterilizer."""
import sand3d as s3d

WHITE = ("painted_metal", "#E8ECE8")
STEEL = ("brushed_steel", "#C4CCD2")
DARK = ("plastic", "#282C32")
GREEN = ("light", "#36E870")
AMBER = ("light", "#F5A623")


def build():
    parts = []

    # White outer jacket hollowed around brushed_steel chamber (460 x 516 x 360 at y=+22)
    bot_wall = s3d.at(
        s3d.material(s3d.box("jacket_bottom", 460, 516, 44), *WHITE),
        x=0,
        y=22,
        z=0,
    )
    top_wall = s3d.at(
        s3d.material(s3d.box("jacket_top", 460, 516, 48), *WHITE),
        x=0,
        y=22,
        z=312,
    )
    back_wall = s3d.at(
        s3d.material(s3d.box("jacket_back", 452, 32, 268), *WHITE),
        x=0,
        y=264,
        z=44,
    )
    left_wall = s3d.at(
        s3d.material(s3d.box("jacket_left", 68, 484, 268), *WHITE),
        x=-196,
        y=6,
        z=44,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("jacket_right", 68, 484, 268), *WHITE),
        x=196,
        y=6,
        z=44,
    )
    parts.extend([bot_wall, top_wall, back_wall, left_wall, right_wall])

    # Top pressure gauge dial + status switches (reaches z=400)
    with s3d.facets(10):
        gauge = s3d.at(
            s3d.material(s3d.cylinder("pressure_gauge_dial", 56, 40), *STEEL),
            x=-120,
            y=-140,
            z=360,
        )
        parts.append(gauge)

    sw_green = s3d.at(
        s3d.material(s3d.box("ready_switch_green", 22, 22, 16), *GREEN),
        x=100,
        y=-140,
        z=360,
    )
    sw_amber = s3d.at(
        s3d.material(s3d.box("heat_switch_amber", 22, 22, 16), *AMBER),
        x=140,
        y=-140,
        z=360,
    )
    parts.extend([sw_green, sw_amber])

    # Deeply hollowed circular brushed_steel sterilization chamber (d=284, depth=420)
    with s3d.facets(14):
        chamber = s3d.at(
            s3d.material(s3d.tube("sterilization_chamber", 284, 240, 420), *STEEL),
            x=0,
            y=-220,
            z=176,
            rx=-90,
        )
        parts.append(chamber)

    # Two stainless instrument trays inside chamber
    for idx, tz in enumerate((118, 178)):
        tray = s3d.at(
            s3d.material(s3d.box(f"instrument_tray_{idx}", 250, 360, 12), *STEEL),
            x=0,
            y=-20,
            z=tz,
        )
        parts.append(tray)

    # Heavy machined brushed_steel latch door (y=-280..-236)
    door_plate = s3d.at(
        s3d.material(s3d.box("autoclave_door_plate", 340, 32, 310), *STEEL),
        x=0,
        y=-252,
        z=25,
    )
    door_latch = s3d.at(
        s3d.material(s3d.box("autoclave_latch_handle", 44, 24, 96), *DARK),
        x=110,
        y=-268,
        z=132,
    )
    door_group = s3d.group("autoclave_door_group", door_plate, door_latch)

    door_joint = s3d.joint(
        "autoclave_door",
        door_group,
        on=s3d.bbox(left_wall, "-X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 110),
    )

    return s3d.assembly("clinic_autoclave_sterilizer", *parts, door_joint)
