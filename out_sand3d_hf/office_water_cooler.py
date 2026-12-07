"""Office bottled water cooler dispenser with hinged lower door."""
import sand3d as s3d

WHITE = ("painted_metal", "#EFF2EE")
DARK = ("plastic", "#363A40")
RED = ("plastic", "#D63228")
BLUE = ("plastic", "#2468B8")
CYAN_GLASS = ("glass", "#7AD4EE")
WATER = ("water", "#52BCE0")
STEEL = ("brushed_steel", "#C4CCD2")


def build():
    parts = []

    # Upright dispenser tower (272 x 340 x 920, side cup dispenser reaches x=+170 -> 340 mm wide)
    base_plate = s3d.at(
        s3d.material(s3d.box("cooler_base_plate", 272, 340, 24), *WHITE),
        x=-34,
        y=0,
        z=0,
    )
    back_wall = s3d.at(
        s3d.material(s3d.box("cooler_back_wall", 272, 24, 536), *WHITE),
        x=-34,
        y=158,
        z=24,
    )
    left_wall = s3d.at(
        s3d.material(s3d.box("cooler_left_wall", 24, 316, 536), *WHITE),
        x=-158,
        y=-12,
        z=24,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("cooler_right_wall", 24, 316, 536), *WHITE),
        x=90,
        y=-12,
        z=24,
    )
    mid_shelf = s3d.at(
        s3d.material(s3d.box("cooler_mid_deck", 272, 340, 28), *WHITE),
        x=-34,
        y=0,
        z=560,
    )
    upper_back = s3d.at(
        s3d.material(s3d.box("cooler_upper_back", 264, 192, 320), *WHITE),
        x=-34,
        y=66,
        z=588,
    )
    top_crown = s3d.at(
        s3d.material(s3d.box("cooler_top_crown", 272, 340, 80), *WHITE),
        x=-34,
        y=0,
        z=840,
    )
    drip_grate = s3d.at(
        s3d.material(s3d.box("slotted_drip_grate", 210, 110, 14), *DARK),
        x=-34,
        y=-100,
        z=588,
    )
    hot_spigot = s3d.at(
        s3d.material(s3d.box("hot_red_spigot", 28, 140, 44), *RED),
        x=-84,
        y=-80,
        z=790,
    )
    cold_spigot = s3d.at(
        s3d.material(s3d.box("cold_blue_spigot", 28, 140, 44), *BLUE),
        x=16,
        y=-80,
        z=790,
    )
    parts.extend([
        base_plate, back_wall, left_wall, right_wall, mid_shelf,
        upper_back, top_crown, drip_grate, hot_spigot, cold_spigot,
    ])

    # Side cylindrical paper-cup dispenser tube & 5-gallon water jug
    with s3d.facets(12):
        cup_tube = s3d.at(
            s3d.material(s3d.cylinder("paper_cup_dispenser", 76, 360), *WHITE),
            x=132,
            y=0,
            z=500,
        )
        jug_neck = s3d.at(
            s3d.material(s3d.cylinder("water_jug_neck", 96, 60), *CYAN_GLASS),
            x=-34,
            y=20,
            z=920,
        )
        jug_body = s3d.at(
            s3d.material(s3d.cylinder("water_jug_body", 270, 380), *CYAN_GLASS),
            x=-34,
            y=20,
            z=980,
        )
        inner_water = s3d.at(
            s3d.material(s3d.cylinder("jug_clear_water", 246, 198), *WATER),
            x=-34,
            y=20,
            z=976,
        )
        parts.extend([cup_tube, jug_neck, jug_body, inner_water])

    # Hinged lower cup-storage door
    door_panel = s3d.at(
        s3d.material(s3d.box("lower_storage_door", 268, 22, 532), *WHITE),
        x=-34,
        y=-164,
        z=26,
    )
    door_handle = s3d.at(
        s3d.material(s3d.box("door_handle", 18, 16, 74), *STEEL),
        x=-136,
        y=-178,
        z=430,
    )
    door_group = s3d.group("cooler_door_group", door_panel, door_handle)

    door_joint = s3d.joint(
        "cooler_base_door",
        door_group,
        on=s3d.bbox(right_wall, "+X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )

    return s3d.assembly("office_water_cooler", *parts, door_joint)
