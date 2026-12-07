"""Freestanding corner-store lottery play-slip writing kiosk with supply door."""
import sand3d as s3d

COBALT = ("painted_metal", "#22559C")
BIRCH = ("birch", "#D8BE92")
SLIP_WHITE = ("plastic", "#F4F4EE")
RED = ("plastic", "#C82E28")
YELLOW = ("painted_metal", "#E8B923")

CAB_W = 580
CAB_D = 440
CAB_H = 860


def build():
    parts = []
    # Cobalt pedestal cabinet (580 x 440 x 860) with hollowed interior
    cab_outer = s3d.at(
        s3d.material(s3d.box("lottery_kiosk_pedestal", CAB_W, CAB_D, CAB_H), *COBALT),
        z=0,
    )
    cab_cav = s3d.at(
        s3d.box("lottery_pedestal_cavity", CAB_W - 48, CAB_D - 40, CAB_H - 60),
        y=24,
        z=30,
    )
    pedestal = s3d.cut(cab_outer, cab_cav)
    parts.append(pedestal)

    # Hinged rear supply door (+Y) on supply_door
    door_panel = s3d.at(
        s3d.material(s3d.box("lottery_supply_door", CAB_W - 60, 20, CAB_H - 80), *COBALT),
        y=CAB_D // 2 - 4,
        z=40,
    )
    door_handle = s3d.at(
        s3d.material(s3d.box("lottery_door_handle", 24, 18, 90), *YELLOW),
        x=-200,
        y=CAB_D // 2 + 10,
        z=420,
    )
    door_grp = s3d.group("lottery_supply_door_group", door_panel, door_handle)
    door_joint = s3d.joint(
        "supply_door",
        door_grp,
        on=s3d.bbox(pedestal, "+X+Y"),
        kind="revolute",
        axis="Z",
        range=(0, 100),
    )
    parts.append(door_joint)

    # Sloped birch writing deck (650 x 500) at z=860..940
    deck = s3d.at(
        s3d.material(s3d.box("lottery_writing_deck", 650, 500, 44), *BIRCH),
        z=860,
    )
    deck_riser = s3d.at(
        s3d.material(s3d.wedge("lottery_deck_slope", 642, 492, 36), *BIRCH),
        z=904,
    )
    parts.extend([deck, deck_riser])

    # 4 slotted plastic slip holders & twin red pencil cups (seated into deck at z=900)
    for i in range(4):
        sx = -225 + i * 150
        holder = s3d.at(
            s3d.material(s3d.box(f"lottery_slip_holder_{i + 1}", 96, 60, 138), *SLIP_WHITE),
            x=sx,
            y=150,
            z=900,
        )
        parts.append(holder)

    with s3d.facets(8):
        for side, cx in [("left", -270), ("right", 270)]:
            cup = s3d.at(
                s3d.material(s3d.cylinder(f"lottery_pencil_cup_{side}", 44, 72), *RED),
                x=cx,
                y=-140,
                z=900,
            )
            parts.append(cup)

    # Yellow header backboard rising to z=1120
    backboard = s3d.at(
        s3d.material(s3d.box("lottery_header_backboard", 650, 36, 180), *YELLOW),
        y=210,
        z=940,
    )
    parts.append(backboard)

    return s3d.assembly("bodega_lottery_play_slip_stand", *parts)
