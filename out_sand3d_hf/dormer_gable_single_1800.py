"""Metric 1800x2100x1850 mm pitched-roof single gable dormer."""
import sand3d as s3d

SAGE = ("pine", "#95A193")
BIRCH = ("birch", "#F3F0E8")
ROOF_DARK = ("painted_metal", "#373E45")
GLASS = ("glass", "#A4D5F0")


def _make_sash(prefix, y_pos, z_bot, h_sash):
    stile_l = s3d.at(
        s3d.material(s3d.box(f"{prefix}_stile_l", 42, 34, h_sash), *BIRCH),
        x=-399,
        y=y_pos,
        z=z_bot,
    )
    stile_r = s3d.at(
        s3d.material(s3d.box(f"{prefix}_stile_r", 42, 34, h_sash), *BIRCH),
        x=399,
        y=y_pos,
        z=z_bot,
    )
    rail_t = s3d.at(
        s3d.material(s3d.box(f"{prefix}_rail_t", 756, 34, 42), *BIRCH),
        x=0,
        y=y_pos,
        z=z_bot + h_sash - 42,
    )
    rail_b = s3d.at(
        s3d.material(s3d.box(f"{prefix}_rail_b", 756, 34, 42), *BIRCH),
        x=0,
        y=y_pos,
        z=z_bot,
    )
    glass = s3d.at(
        s3d.material(s3d.box(f"{prefix}_glass", 756, 12, h_sash - 84), *GLASS),
        x=0,
        y=y_pos,
        z=z_bot + 42,
    )
    return s3d.group(f"{prefix}_group", stile_l, stile_r, rail_t, rail_b, glass)


def build():
    # Cheek walls & rear tie slab seated at z=0
    base_plate = s3d.at(
        s3d.material(s3d.box("dormer_base_plate", 1400, 1960, 80), *SAGE),
        x=0,
        y=60,
        z=0,
    )
    cheek_l = s3d.at(
        s3d.material(s3d.box("dormer_cheek_left", 140, 1940, 1220), *SAGE),
        x=-630,
        y=60,
        z=80,
    )
    cheek_r = s3d.at(
        s3d.material(s3d.box("dormer_cheek_right", 140, 1940, 1220), *SAGE),
        x=630,
        y=60,
        z=80,
    )
    front_sill_wall = s3d.at(
        s3d.material(s3d.box("front_sill_wall", 1120, 140, 160), *SAGE),
        x=0,
        y=-840,
        z=80,
    )
    front_pier_l = s3d.at(
        s3d.material(s3d.box("front_pier_left", 140, 140, 1060), *SAGE),
        x=-490,
        y=-840,
        z=240,
    )
    front_pier_r = s3d.at(
        s3d.material(s3d.box("front_pier_right", 140, 140, 1060), *SAGE),
        x=490,
        y=-840,
        z=240,
    )
    gable_tympanum = s3d.at(
        s3d.material(
            s3d.extrude(
                "gable_front_tympanum",
                s3d.poly([(-700, 0), (700, 0), (0, 520)]),
                140,
            ),
            *SAGE,
        ),
        x=0,
        y=-770,
        z=1300,
        rx=90,
    )

    # White birch window casing
    sill = s3d.at(
        s3d.material(s3d.box("birch_sill", 940, 180, 40), *BIRCH),
        x=0,
        y=-850,
        z=220,
    )
    casing_t = s3d.at(
        s3d.material(s3d.box("birch_casing_top", 940, 164, 44), *BIRCH),
        x=0,
        y=-845,
        z=1260,
    )

    upper_sash = _make_sash("upper_sash", -820, 750, 510)
    lower_sash = _make_sash("lower_sash", -860, 260, 520)

    sash_joint = s3d.joint(
        "dormer_sash_slide",
        lower_sash,
        on=s3d.bbox(front_pier_l, "+X-Y"),
        kind="prismatic",
        axis="Z",
        range=(0, 460),
    )

    # 6:12 charcoal mini-gable roof (1800 x 2100, peak at z=1850)
    roof_l = s3d.at(
        s3d.material(s3d.box("gable_roof_left", 992, 2100, 60), *ROOF_DARK),
        x=-444,
        y=0,
        z=1546,
        ry=-31,
    )
    roof_r = s3d.at(
        s3d.material(s3d.box("gable_roof_right", 992, 2100, 60), *ROOF_DARK),
        x=444,
        y=0,
        z=1546,
        ry=31,
    )

    return s3d.assembly(
        "dormer_gable_single_1800",
        base_plate,
        cheek_l,
        cheek_r,
        front_sill_wall,
        front_pier_l,
        front_pier_r,
        gable_tympanum,
        sill,
        casing_t,
        upper_sash,
        sash_joint,
        roof_l,
        roof_r,
    )
