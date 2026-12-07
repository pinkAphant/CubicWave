"""C12 3000x240x3000 mm mulled twin double-hung front window wall."""
import sand3d as s3d

SAGE = ("pine", "#95A193")
BIRCH = ("birch", "#F4F2EC")
GLASS = ("glass", "#9ED0EC")


def _make_sash(prefix, cx, y_pos, z_bot, w_sash, h_sash):
    hw = w_sash // 2 - 22
    inner_w = w_sash - 88
    stile_l = s3d.at(
        s3d.material(s3d.box(f"{prefix}_stile_l", 44, 34, h_sash), *BIRCH),
        x=cx - hw,
        y=y_pos,
        z=z_bot,
    )
    stile_r = s3d.at(
        s3d.material(s3d.box(f"{prefix}_stile_r", 44, 34, h_sash), *BIRCH),
        x=cx + hw,
        y=y_pos,
        z=z_bot,
    )
    rail_t = s3d.at(
        s3d.material(s3d.box(f"{prefix}_rail_t", inner_w, 34, 44), *BIRCH),
        x=cx,
        y=y_pos,
        z=z_bot + h_sash - 44,
    )
    rail_b = s3d.at(
        s3d.material(s3d.box(f"{prefix}_rail_b", inner_w, 34, 44), *BIRCH),
        x=cx,
        y=y_pos,
        z=z_bot,
    )
    glass = s3d.at(
        s3d.material(s3d.box(f"{prefix}_glass", inner_w, 12, h_sash - 88), *GLASS),
        x=cx,
        y=y_pos,
        z=z_bot + 44,
    )
    return s3d.group(f"{prefix}_group", stile_l, stile_r, rail_t, rail_b, glass)


def build():
    pier_l = s3d.at(
        s3d.material(s3d.box("wall_pier_left", 480, 220, 3000), *SAGE),
        x=-1260,
        y=0,
        z=0,
    )
    pier_r = s3d.at(
        s3d.material(s3d.box("wall_pier_right", 480, 220, 3000), *SAGE),
        x=1260,
        y=0,
        z=0,
    )
    wall_bot = s3d.at(
        s3d.material(s3d.box("wall_lower_spandrel", 2040, 212, 850), *SAGE),
        x=0,
        y=0,
        z=0,
    )
    wall_top = s3d.at(
        s3d.material(s3d.box("wall_upper_lintel", 2040, 212, 650), *SAGE),
        x=0,
        y=0,
        z=2350,
    )

    sill = s3d.at(
        s3d.material(s3d.box("birch_window_sill", 2140, 240, 44), *BIRCH),
        x=0,
        y=0,
        z=850,
    )
    casing_top = s3d.at(
        s3d.material(s3d.box("birch_casing_top", 2140, 240, 56), *BIRCH),
        x=0,
        y=0,
        z=2294,
    )
    mullion = s3d.at(
        s3d.material(s3d.box("central_birch_mullion", 100, 240, 1400), *BIRCH),
        x=0,
        y=0,
        z=894,
    )

    # Fixed upper sashes
    upper_l = _make_sash("upper_sash_l", -530, 26, 1594, 960, 700)
    upper_r = _make_sash("upper_sash_r", 530, 26, 1594, 960, 700)

    # Sliding lower sashes
    lower_l = _make_sash("lower_sash_l", -530, -26, 894, 960, 720)
    lower_r = _make_sash("lower_sash_r", 530, -26, 894, 960, 720)

    j_l = s3d.joint(
        "twin_sash_l_slide",
        lower_l,
        on=s3d.bbox(mullion, "-X-Y"),
        kind="prismatic",
        axis="Z",
        range=(0, 640),
    )
    j_r = s3d.joint(
        "twin_sash_r_slide",
        lower_r,
        on=s3d.bbox(mullion, "+X-Y"),
        kind="prismatic",
        axis="Z",
        range=(0, 640),
    )

    return s3d.assembly(
        "c12_win_wall_double_hung_twin_3x3",
        pier_l,
        pier_r,
        wall_bot,
        wall_top,
        sill,
        casing_top,
        mullion,
        upper_l,
        upper_r,
        j_l,
        j_r,
    )
