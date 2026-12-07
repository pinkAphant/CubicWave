"""Large 2100mm marble-top breakfast-bar kitchen island."""
import sand3d as s3d

BIRCH = ("birch", "#E8E2D6")
MARBLE = ("marble", "#ECE9E2")
BRASS = ("brass", "#C89B42")


def build():
    parts = []

    # Cream birch island base (2040 x 620 x 855 at y=-160)
    toe_kick = s3d.at(
        s3d.material(s3d.box("island_toe_kick", 2020, 540, 100), *BIRCH),
        x=0,
        y=-140,
        z=0,
    )
    bot_deck = s3d.at(
        s3d.material(s3d.box("island_bot_deck", 2040, 620, 24), *BIRCH),
        x=0,
        y=-160,
        z=100,
    )
    back_panel = s3d.at(
        s3d.material(s3d.box("island_back_panel", 2032, 24, 731), *BIRCH),
        x=0,
        y=134,
        z=124,
    )
    side_l = s3d.at(
        s3d.material(s3d.box("island_side_left", 28, 596, 731), *BIRCH),
        x=-1006,
        y=-172,
        z=124,
    )
    side_r = s3d.at(
        s3d.material(s3d.box("island_side_right", 28, 596, 731), *BIRCH),
        x=1006,
        y=-172,
        z=124,
    )
    mid_shelf = s3d.at(
        s3d.material(s3d.box("island_mid_shelf", 1984, 560, 22), *BIRCH),
        x=0,
        y=-160,
        z=390,
    )
    drawer_rail = s3d.at(
        s3d.material(s3d.box("island_drawer_rail", 1984, 560, 22), *BIRCH),
        x=0,
        y=-160,
        z=660,
    )
    marble_top = s3d.at(
        s3d.material(s3d.box("marble_slab_countertop", 2100, 960, 45), *MARBLE),
        x=0,
        y=0,
        z=855,
    )
    parts.extend([toe_kick, bot_deck, back_panel, side_l, side_r, mid_shelf, drawer_rail, marble_top])

    # Bay dividers
    for dx in (-330, 330):
        div = s3d.at(
            s3d.material(s3d.box(f"bay_divider_{dx}", 22, 560, 731), *BIRCH),
            x=dx,
            y=-160,
            z=124,
        )
        parts.append(div)

    # 3 bays: each with sliding utensil drawer + hinged lower cupboard door
    for idx, cx in enumerate((-660, 0, 660), start=1):
        d_box = s3d.at(
            s3d.material(s3d.box(f"utensil_drawer_{idx}", 628, 560, 158), *BIRCH),
            x=cx,
            y=-170,
            z=688,
        )
        d_pull = s3d.at(
            s3d.material(s3d.box(f"drawer_pull_{idx}", 140, 24, 18), *BRASS),
            x=cx,
            y=-458,
            z=758,
        )
        d_group = s3d.group(f"drawer_group_{idx}", d_box, d_pull)
        parts.append(
            s3d.joint(
                f"drawer_{idx}",
                d_group,
                on=s3d.bbox(back_panel, "-Y+Z"),
                kind="prismatic",
                axis="-Y",
                range=(0, 380),
            )
        )

        dr_panel = s3d.at(
            s3d.material(s3d.box(f"cupboard_door_{idx}", 634, 24, 548), *BIRCH),
            x=cx,
            y=-450,
            z=108,
        )
        dr_pull = s3d.at(
            s3d.material(s3d.box(f"door_pull_{idx}", 18, 18, 96), *BRASS),
            x=cx + 260,
            y=-468,
            z=540,
        )
        dr_group = s3d.group(f"door_group_{idx}", dr_panel, dr_pull)
        parts.append(
            s3d.joint(
                f"door_{idx}",
                dr_group,
                on=s3d.bbox(side_l, "-X-Y"),
                kind="revolute",
                axis="-Z",
                range=(0, 105),
            )
        )

    return s3d.assembly("kitchen_island_marble_2100", *parts)
