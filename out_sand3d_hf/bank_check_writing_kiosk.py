"""Freestanding bank lobby check-and-deposit-slip standing desk (1200x620x1120mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#563520")
MARBLE = ("marble", "#EBE5D8")
BRASS = ("brass", "#D4A446")
GLASS = ("glass", "#DDF0F4")
BLACK = ("plastic", "#202226")


def build():
    # Hollowed walnut base pedestal (960x480x960 at z=0)
    base_floor = s3d.at(s3d.material(s3d.box("pedestal_floor", 960, 480, 50), *WALNUT), x=0, y=0, z=0)
    side_l = s3d.at(s3d.material(s3d.box("pedestal_side_l", 60, 480, 910), *WALNUT), x=-450, y=0, z=50)
    side_r = s3d.at(s3d.material(s3d.box("pedestal_side_r", 60, 480, 910), *WALNUT), x=450, y=0, z=50)
    front_wall = s3d.at(s3d.material(s3d.box("pedestal_front_wall", 840, 60, 910), *WALNUT), x=0, y=-210, z=50)
    top_plate = s3d.at(s3d.material(s3d.box("pedestal_top_plate", 840, 420, 40), *WALNUT), x=0, y=30, z=920)

    # Rear hinged access door
    rear_door = s3d.at(s3d.material(s3d.box("kiosk_base_door_panel", 836, 22, 864), *WALNUT), x=0, y=229, z=52)
    rear_knob = s3d.at(s3d.material(s3d.box("kiosk_base_door_knob", 20, 18, 50), *BRASS), x=350, y=246, z=480)
    door_grp = s3d.group("kiosk_base_door_group", rear_door, rear_knob)
    s3d.joint(
        "kiosk_base_door",
        door_grp,
        on=s3d.bbox(side_l, "+X+Y-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 105),
    )

    # Thick cream marble writing tabletop at z=960..1010
    tabletop = s3d.at(s3d.material(s3d.chamfer(s3d.box("marble_tabletop", 1200, 620, 50), 4), *MARBLE), x=0, y=0, z=960)

    # Central brass-and-glass deposit-slip cubby divider (z=1010..1120)
    cubby_base = s3d.at(s3d.material(s3d.box("cubby_brass_base", 680, 160, 20), *BRASS), x=0, y=0, z=1010)
    cubby_post_l = s3d.at(s3d.material(s3d.box("cubby_post_l", 20, 160, 90), *BRASS), x=-330, y=0, z=1030)
    cubby_post_r = s3d.at(s3d.material(s3d.box("cubby_post_r", 20, 160, 90), *BRASS), x=330, y=0, z=1030)
    cubby_glass = s3d.at(s3d.material(s3d.box("cubby_glass_divider", 640, 12, 90), *GLASS), x=0, y=0, z=1030)

    # Two black pens and built-in waste slip chute
    pen_l = s3d.at(s3d.material(s3d.box("chained_pen_l", 14, 130, 12), *BLACK), x=-420, y=-140, z=1010, rz=18)
    pen_r = s3d.at(s3d.material(s3d.box("chained_pen_r", 14, 130, 12), *BLACK), x=420, y=-140, z=1010, rz=-18)
    chute = s3d.at(s3d.material(s3d.box("waste_slip_chute", 120, 60, 16), *BRASS), x=0, y=-180, z=1004)

    return s3d.assembly(
        "bank_check_writing_kiosk",
        base_floor,
        side_l,
        side_r,
        front_wall,
        top_plate,
        door_grp,
        tabletop,
        cubby_base,
        cubby_post_l,
        cubby_post_r,
        cubby_glass,
        pen_l,
        pen_r,
        chute,
    )
