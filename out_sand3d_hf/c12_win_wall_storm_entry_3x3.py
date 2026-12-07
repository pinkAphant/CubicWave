"""C12 3000x280x3000 mm dual-door suburban front entry wall."""
import sand3d as s3d

SAGE = ("pine", "#95A193")
BIRCH = ("birch", "#F4F2EC")
OAK = ("oak", "#8A5D38")
ALUMINIUM = ("aluminium", "#E8EAEC")
GLASS = ("glass", "#A6D5EE")
BRASS = ("brass", "#D8A84E")


def build():
    pier_l = s3d.at(
        s3d.material(s3d.box("wall_pier_left", 1000, 220, 3000), *SAGE),
        x=-1000,
        y=0,
        z=0,
    )
    pier_r = s3d.at(
        s3d.material(s3d.box("wall_pier_right", 1000, 220, 3000), *SAGE),
        x=1000,
        y=0,
        z=0,
    )
    lintel = s3d.at(
        s3d.material(s3d.box("wall_upper_lintel", 1000, 212, 830), *SAGE),
        x=0,
        y=0,
        z=2170,
    )
    threshold = s3d.at(
        s3d.material(s3d.box("aluminium_threshold", 992, 280, 20), *ALUMINIUM),
        x=0,
        y=0,
        z=0,
    )
    casing_top = s3d.at(
        s3d.material(s3d.box("birch_casing_top", 1080, 260, 50), *BIRCH),
        x=0,
        y=0,
        z=2120,
    )
    casing_l = s3d.at(
        s3d.material(s3d.box("birch_casing_left", 40, 260, 2100), *BIRCH),
        x=-480,
        y=0,
        z=20,
    )
    casing_r = s3d.at(
        s3d.material(s3d.box("birch_casing_right", 40, 260, 2100), *BIRCH),
        x=480,
        y=0,
        z=20,
    )

    # Inward-swinging solid oak main entry door (y=+60)
    main_panel = s3d.at(
        s3d.material(s3d.box("oak_main_door_leaf", 916, 44, 2094), *OAK),
        x=0,
        y=60,
        z=22,
    )
    main_knob = s3d.at(
        s3d.material(s3d.box("main_door_handle", 36, 24, 96), *BRASS),
        x=380,
        y=26,
        z=960,
    )
    main_door = s3d.group("main_entry_door_group", main_panel, main_knob)

    # Outward-swinging full-view aluminium & glass storm door (y=-75)
    storm_stile_l = s3d.at(
        s3d.material(s3d.box("storm_stile_l", 64, 34, 2094), *ALUMINIUM),
        x=-426,
        y=-75,
        z=22,
    )
    storm_stile_r = s3d.at(
        s3d.material(s3d.box("storm_stile_r", 64, 34, 2094), *ALUMINIUM),
        x=426,
        y=-75,
        z=22,
    )
    storm_rail_t = s3d.at(
        s3d.material(s3d.box("storm_rail_t", 788, 34, 74), *ALUMINIUM),
        x=0,
        y=-75,
        z=2042,
    )
    storm_rail_b = s3d.at(
        s3d.material(s3d.box("storm_rail_b", 788, 34, 140), *ALUMINIUM),
        x=0,
        y=-75,
        z=22,
    )
    storm_glass = s3d.at(
        s3d.material(s3d.box("storm_door_glass", 788, 12, 1880), *GLASS),
        x=0,
        y=-75,
        z=162,
    )
    storm_door = s3d.group(
        "storm_door_group",
        storm_stile_l,
        storm_stile_r,
        storm_rail_t,
        storm_rail_b,
        storm_glass,
    )

    j_main = s3d.joint(
        "main_entry_door_hinge",
        main_door,
        on=s3d.bbox(casing_l, "+X+Y"),
        kind="revolute",
        axis="Z",
        range=(0, 100),
    )
    j_storm = s3d.joint(
        "storm_door_hinge",
        storm_door,
        on=s3d.bbox(casing_l, "+X-Y"),
        kind="revolute",
        axis="Z",
        range=(-105, 0),
    )

    return s3d.assembly(
        "c12_win_wall_storm_entry_3x3",
        pier_l,
        pier_r,
        lintel,
        threshold,
        casing_top,
        casing_l,
        casing_r,
        j_main,
        j_storm,
    )
