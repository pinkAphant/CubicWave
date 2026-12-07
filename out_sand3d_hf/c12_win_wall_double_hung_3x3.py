"""C12 3000x240x3000 mm double-hung front window wall."""
import sand3d as s3d

SAGE = ("pine", "#95A193")
BIRCH = ("birch", "#F4F2EC")
GLASS = ("glass", "#9ED0EC")


def _make_sash(prefix, y_pos, z_bot, h_sash):
    stile_l = s3d.at(
        s3d.material(s3d.box(f"{prefix}_stile_l", 48, 34, h_sash), *BIRCH),
        x=-516,
        y=y_pos,
        z=z_bot,
    )
    stile_r = s3d.at(
        s3d.material(s3d.box(f"{prefix}_stile_r", 48, 34, h_sash), *BIRCH),
        x=516,
        y=y_pos,
        z=z_bot,
    )
    rail_t = s3d.at(
        s3d.material(s3d.box(f"{prefix}_rail_t", 984, 34, 48), *BIRCH),
        x=0,
        y=y_pos,
        z=z_bot + h_sash - 48,
    )
    rail_b = s3d.at(
        s3d.material(s3d.box(f"{prefix}_rail_b", 984, 34, 48), *BIRCH),
        x=0,
        y=y_pos,
        z=z_bot,
    )
    muntin_v = s3d.at(
        s3d.material(s3d.box(f"{prefix}_muntin_v", 18, 22, h_sash - 88), *BIRCH),
        x=0,
        y=y_pos,
        z=z_bot + 44,
    )
    glass = s3d.at(
        s3d.material(s3d.box(f"{prefix}_glass", 984, 12, h_sash - 96), *GLASS),
        x=0,
        y=y_pos,
        z=z_bot + 48,
    )
    return s3d.group(f"{prefix}_group", stile_l, stile_r, rail_t, rail_b, muntin_v, glass)


def build():
    # Separate piers, sill wall, lintel (220 mm thick)
    pier_l = s3d.at(
        s3d.material(s3d.box("wall_pier_left", 950, 220, 3000), *SAGE),
        x=-1025,
        y=0,
        z=0,
    )
    pier_r = s3d.at(
        s3d.material(s3d.box("wall_pier_right", 950, 220, 3000), *SAGE),
        x=1025,
        y=0,
        z=0,
    )
    wall_bot = s3d.at(
        s3d.material(s3d.box("wall_lower_spandrel", 1100, 212, 850), *SAGE),
        x=0,
        y=0,
        z=0,
    )
    wall_top = s3d.at(
        s3d.material(s3d.box("wall_upper_lintel", 1100, 212, 650), *SAGE),
        x=0,
        y=0,
        z=2350,
    )

    # White birch projecting sill & casing (240 mm deep)
    sill = s3d.at(
        s3d.material(s3d.box("birch_window_sill", 1220, 240, 44), *BIRCH),
        x=0,
        y=0,
        z=850,
    )
    casing_top = s3d.at(
        s3d.material(s3d.box("birch_casing_top", 1220, 240, 56), *BIRCH),
        x=0,
        y=0,
        z=2294,
    )
    casing_l = s3d.at(
        s3d.material(s3d.box("birch_casing_left", 60, 240, 1400), *BIRCH),
        x=-576,
        y=0,
        z=894,
    )
    casing_r = s3d.at(
        s3d.material(s3d.box("birch_casing_right", 60, 240, 1400), *BIRCH),
        x=576,
        y=0,
        z=894,
    )

    lower_sash = _make_sash("lower_sash", -26, 894, 720)
    upper_sash = _make_sash("upper_sash", 26, 1574, 720)

    j_lower = s3d.joint(
        "sash_lower_slide",
        lower_sash,
        on=s3d.bbox(casing_l, "+X-Y"),
        kind="prismatic",
        axis="Z",
        range=(0, 640),
    )
    j_upper = s3d.joint(
        "sash_upper_slide",
        upper_sash,
        on=s3d.bbox(casing_r, "-X+Y"),
        kind="prismatic",
        axis="Z",
        range=(-640, 0),
    )

    return s3d.assembly(
        "c12_win_wall_double_hung_3x3",
        pier_l,
        pier_r,
        wall_bot,
        wall_top,
        sill,
        casing_top,
        casing_l,
        casing_r,
        j_lower,
        j_upper,
    )
