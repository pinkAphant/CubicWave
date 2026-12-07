"""C12 3000x240x3000 mm picture window wall with flanking casement vents."""
import sand3d as s3d

SAGE = ("pine", "#95A193")
BIRCH = ("birch", "#F4F2EC")
GLASS = ("glass", "#9ED0EC")


def _make_vent(prefix, cx):
    stile_l = s3d.at(
        s3d.material(s3d.box(f"{prefix}_stile_l", 42, 40, 1412), *BIRCH),
        x=cx - 205,
        y=-20,
        z=894,
    )
    stile_r = s3d.at(
        s3d.material(s3d.box(f"{prefix}_stile_r", 42, 40, 1412), *BIRCH),
        x=cx + 205,
        y=-20,
        z=894,
    )
    rail_t = s3d.at(
        s3d.material(s3d.box(f"{prefix}_rail_t", 368, 40, 42), *BIRCH),
        x=cx,
        y=-20,
        z=2264,
    )
    rail_b = s3d.at(
        s3d.material(s3d.box(f"{prefix}_rail_b", 368, 40, 42), *BIRCH),
        x=cx,
        y=-20,
        z=894,
    )
    glass = s3d.at(
        s3d.material(s3d.box(f"{prefix}_glass", 368, 12, 1328), *GLASS),
        x=cx,
        y=-20,
        z=936,
    )
    return s3d.group(f"{prefix}_group", stile_l, stile_r, rail_t, rail_b, glass)


def build():
    pier_l = s3d.at(
        s3d.material(s3d.box("wall_pier_left", 360, 220, 3000), *SAGE),
        x=-1320,
        y=0,
        z=0,
    )
    pier_r = s3d.at(
        s3d.material(s3d.box("wall_pier_right", 360, 220, 3000), *SAGE),
        x=1320,
        y=0,
        z=0,
    )
    wall_bot = s3d.at(
        s3d.material(s3d.box("wall_lower_spandrel", 2280, 212, 850), *SAGE),
        x=0,
        y=0,
        z=0,
    )
    wall_top = s3d.at(
        s3d.material(s3d.box("wall_upper_lintel", 2280, 212, 650), *SAGE),
        x=0,
        y=0,
        z=2350,
    )

    sill = s3d.at(
        s3d.material(s3d.box("birch_window_sill", 2360, 240, 44), *BIRCH),
        x=0,
        y=0,
        z=850,
    )
    casing_top = s3d.at(
        s3d.material(s3d.box("birch_casing_top", 2360, 240, 44), *BIRCH),
        x=0,
        y=0,
        z=2306,
    )
    mullion_l = s3d.at(
        s3d.material(s3d.box("birch_mullion_l", 64, 240, 1412), *BIRCH),
        x=-652,
        y=0,
        z=894,
    )
    mullion_r = s3d.at(
        s3d.material(s3d.box("birch_mullion_r", 64, 240, 1412), *BIRCH),
        x=652,
        y=0,
        z=894,
    )
    picture_glass = s3d.at(
        s3d.material(s3d.box("center_picture_glass", 1240, 18, 1412), *GLASS),
        x=0,
        y=0,
        z=894,
    )

    vent_l = _make_vent("vent_l", -912)
    vent_r = _make_vent("vent_r", 912)

    j_l = s3d.joint(
        "flank_casement_l_hinge",
        vent_l,
        on=s3d.bbox(pier_l, "+X-Y"),
        kind="revolute",
        axis="Z",
        range=(-90, 0),
    )
    j_r = s3d.joint(
        "flank_casement_r_hinge",
        vent_r,
        on=s3d.bbox(pier_r, "-X-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 90),
    )

    return s3d.assembly(
        "c12_win_wall_picture_flank_3x3",
        pier_l,
        pier_r,
        wall_bot,
        wall_top,
        sill,
        casing_top,
        mullion_l,
        mullion_r,
        picture_glass,
        j_l,
        j_r,
    )
