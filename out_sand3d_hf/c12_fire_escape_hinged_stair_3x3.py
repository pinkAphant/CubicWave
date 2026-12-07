"""C12-hybrid 950x2600x3000 mm counterweighted pivoting steel fire-escape stair."""
import sand3d as s3d

STEEL = ("steel", "#2B3036")
CONCRETE = ("concrete", "#7C7E7B")


def build():
    parts = []

    # Stationary wall-bracket C12 root at +Y (reaches z=3000)
    wall_plate_l = s3d.at(
        s3d.material(s3d.box("wall_bracket_left", 60, 140, 1800), *STEEL),
        x=-445,
        y=1230,
        z=1200,
    )
    wall_plate_r = s3d.at(
        s3d.material(s3d.box("wall_bracket_right", 60, 140, 1800), *STEEL),
        x=445,
        y=1230,
        z=1200,
    )
    trunnion = s3d.at(
        s3d.material(s3d.box("wall_pivot_trunnion", 940, 180, 120), *STEEL),
        x=0,
        y=1210,
        z=1240,
    )
    parts.extend([wall_plate_l, wall_plate_r, trunnion])

    # Pivoting 12-tread grated steel escape stair + counterweight drum + handrails
    flight_parts = []
    for side, sx in (("l", -445), ("r", 445)):
        stringer = s3d.at(
            s3d.material(s3d.box(f"stair_stringer_{side}", 44, 2680, 160), *STEEL),
            x=sx,
            y=-40,
            z=650,
            rx=28,
        )
        handrail = s3d.at(
            s3d.material(s3d.box(f"stair_handrail_{side}", 36, 2680, 36), *STEEL),
            x=sx,
            y=-40,
            z=1490,
            rx=28,
        )
        post_bot = s3d.at(
            s3d.material(s3d.box(f"rail_post_bot_{side}", 28, 28, 860), *STEEL),
            x=sx,
            y=-1260,
            z=0,
        )
        post_top = s3d.at(
            s3d.material(s3d.box(f"rail_post_top_{side}", 28, 28, 860), *STEEL),
            x=sx,
            y=1140,
            z=1280,
        )
        flight_parts.extend([stringer, handrail, post_bot, post_top])

    for i in range(12):
        ty = -1200 + i * 210
        tz = 100 + i * 110
        tread = s3d.at(
            s3d.material(s3d.box(f"grated_tread_{i}", 866, 200, 32), *STEEL),
            x=0,
            y=ty,
            z=tz,
        )
        flight_parts.append(tread)

    with s3d.facets(10):
        counterweight = s3d.at(
            s3d.material(s3d.cylinder("concrete_counterweight", 340, 820), *CONCRETE),
            x=-410,
            y=1080,
            z=1360,
            ry=90,
        )
        flight_parts.append(counterweight)

    stair_flight = s3d.group("fire_stair_flight_group", *flight_parts)
    stair_joint = s3d.joint(
        "fire_stair_swing",
        stair_flight,
        on=s3d.bbox(trunnion, "-Y"),
        kind="revolute",
        axis="X",
        range=(-38, 0),
    )

    return s3d.assembly("c12_fire_escape_hinged_stair_3x3", *parts, stair_joint)
