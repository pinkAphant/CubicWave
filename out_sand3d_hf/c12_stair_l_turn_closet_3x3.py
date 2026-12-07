"""C12 3000x3000x3000 mm L-turn staircase with under-stair storage closet."""
import sand3d as s3d

OAK = ("oak", "#BE8F58")
DRYWALL = ("ceramic", "#EFECE4")
BIRCH = ("birch", "#F3F0E8")
BRASS = ("brass", "#C89B42")


def build():
    parts = []

    # Corner landing at (-1000, +1000, z=1000)
    landing = s3d.at(
        s3d.material(s3d.box("corner_landing_deck", 1000, 1000, 120), *OAK),
        x=-1000,
        y=1000,
        z=880,
    )
    parts.append(landing)

    # Lower 5 oak treads rising z=0..1000 along +Y on x=-1000
    for i in range(5):
        tread = s3d.at(
            s3d.material(s3d.box(f"lower_oak_tread_{i}", 992, 260, 44), *OAK),
            x=-1000,
            y=-500 + i * 250,
            z=156 + i * 180,
        )
        parts.append(tread)

    # Upper 10 oak treads rising z=1000..3000 along +X on y=+1000
    for i in range(10):
        tread = s3d.at(
            s3d.material(s3d.box(f"upper_oak_tread_{i}", 260, 992, 44), *OAK),
            x=-430 + i * 200,
            y=1004,
            z=1156 + i * 200,
        )
        parts.append(tread)

    # Stringers supporting treads
    lower_stringer = s3d.at(
        s3d.material(s3d.box("lower_stringer", 80, 1150, 180), *DRYWALL),
        x=-548,
        y=0,
        z=480,
        rx=35,
    )
    upper_stringer = s3d.at(
        s3d.material(s3d.box("upper_stringer", 1950, 72, 180), *DRYWALL),
        x=480,
        y=540,
        z=1980,
        ry=-44,
    )
    parts.extend([lower_stringer, upper_stringer])

    # Drywall under-stair closet enclosure (x=-500..+1500, y=+500..+1500)
    rear_wall = s3d.at(
        s3d.material(s3d.box("closet_rear_wall", 1992, 80, 2910), *DRYWALL),
        x=500,
        y=1456,
        z=40,
    )
    end_wall = s3d.at(
        s3d.material(s3d.box("closet_right_wall", 80, 920, 2920), *DRYWALL),
        x=1456,
        y=960,
        z=40,
    )
    front_pier_l = s3d.at(
        s3d.material(s3d.box("closet_front_pier_l", 600, 80, 1710), *DRYWALL),
        x=-200,
        y=540,
        z=40,
    )
    front_pier_r = s3d.at(
        s3d.material(s3d.box("closet_front_pier_r", 570, 80, 1910), *DRYWALL),
        x=1135,
        y=540,
        z=40,
    )
    front_lintel = s3d.at(
        s3d.material(s3d.box("closet_front_lintel", 750, 80, 400), *DRYWALL),
        x=475,
        y=540,
        z=1750,
    )
    floor_pad = s3d.at(
        s3d.material(s3d.box("closet_floor_pad", 3000, 3000, 40), *DRYWALL),
        x=0,
        y=0,
        z=0,
    )
    parts.extend([rear_wall, end_wall, front_pier_l, front_pier_r, front_lintel, floor_pad])

    # Hinged birch closet door (750 x 1750)
    door_panel = s3d.at(
        s3d.material(s3d.box("birch_closet_door", 740, 36, 1740), *BIRCH),
        x=475,
        y=520,
        z=42,
    )
    door_knob = s3d.at(
        s3d.material(s3d.box("brass_closet_knob", 24, 24, 44), *BRASS),
        x=780,
        y=492,
        z=920,
    )
    closet_door = s3d.group("under_stair_door_group", door_panel, door_knob)

    door_joint = s3d.joint(
        "under_stair_door_hinge",
        closet_door,
        on=s3d.bbox(front_pier_l, "+X-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 100),
    )

    return s3d.assembly("c12_stair_l_turn_closet_3x3", *parts, door_joint)
