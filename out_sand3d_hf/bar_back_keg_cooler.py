"""Under-bar black 2-door glass-front beer bottle and keg cooler."""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
STEEL = ("brushed_steel", "#B8C0C6")
CHROME = ("chrome", "#D2D7DC")
LIGHT = ("light", "#D8F0FF")
GLASS = ("glass", "#DDF0F4")
BOTTLE_GREEN = ("glass", "#2E7D32")
BOTTLE_BROWN = ("glass", "#6D4C2F")


def build():
    parts = []

    # Matte black chassis (1520 x 600 x 880 at y=+20) + brushed_steel worktop (z=880..920)
    bot_wall = s3d.at(
        s3d.material(s3d.box("cooler_bot_wall", 1520, 600, 50), *BLACK),
        x=0,
        y=20,
        z=0,
    )
    back_wall = s3d.at(
        s3d.material(s3d.box("cooler_back_wall", 1512, 32, 830), *BLACK),
        x=0,
        y=300,
        z=50,
    )
    left_wall = s3d.at(
        s3d.material(s3d.box("cooler_left_wall", 36, 568, 830), *BLACK),
        x=-742,
        y=4,
        z=50,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("cooler_right_wall", 36, 568, 830), *BLACK),
        x=742,
        y=4,
        z=50,
    )
    comp_grille = s3d.at(
        s3d.material(s3d.box("compressor_vent_grille", 240, 568, 830), *BLACK),
        x=604,
        y=4,
        z=50,
    )
    worktop = s3d.at(
        s3d.material(s3d.box("steel_worktop_slab", 1520, 640, 40), *STEEL),
        x=0,
        y=0,
        z=880,
    )
    interior_light = s3d.at(
        s3d.material(s3d.box("interior_cool_light", 1140, 24, 16), *LIGHT),
        x=-120,
        y=0,
        z=864,
    )
    parts.extend([bot_wall, back_wall, left_wall, right_wall, comp_grille, worktop, interior_light])

    # Two chrome shelves stocked with green & brown glass beer bottles
    for s_idx, sz in enumerate((320, 600)):
        shelf = s3d.at(
            s3d.material(s3d.box(f"chrome_shelf_{s_idx}", 1220, 500, 14), *CHROME),
            x=-114,
            y=20,
            z=sz,
        )
        parts.append(shelf)
        with s3d.facets(6):
            for b_idx, bx in enumerate((-520, -340, -160, 20, 200)):
                bottle = s3d.at(
                    s3d.material(
                        s3d.cylinder(f"beer_bottle_{s_idx}_{b_idx}", 58, 170),
                        *(BOTTLE_GREEN if (s_idx + b_idx) % 2 == 0 else BOTTLE_BROWN),
                    ),
                    x=bx,
                    y=-100,
                    z=sz + 14,
                )
                parts.append(bottle)

    # Twin framed glass doors
    for side, cx, anchor_w, ax, jname in (
        ("l", -418, left_wall, "-Z", "keg_door_l"),
        ("r", 190, comp_grille, "Z", "keg_door_r"),
    ):
        st_l = s3d.at(
            s3d.material(s3d.box(f"door_stile_l_{side}", 44, 28, 824), *BLACK),
            x=cx - 280,
            y=-296,
            z=52,
        )
        st_r = s3d.at(
            s3d.material(s3d.box(f"door_stile_r_{side}", 44, 28, 824), *BLACK),
            x=cx + 280,
            y=-296,
            z=52,
        )
        rl_t = s3d.at(
            s3d.material(s3d.box(f"door_rail_t_{side}", 516, 28, 44), *BLACK),
            x=cx,
            y=-296,
            z=832,
        )
        rl_b = s3d.at(
            s3d.material(s3d.box(f"door_rail_b_{side}", 516, 28, 44), *BLACK),
            x=cx,
            y=-296,
            z=52,
        )
        gl = s3d.at(
            s3d.material(s3d.box(f"door_glass_{side}", 516, 12, 736), *GLASS),
            x=cx,
            y=-296,
            z=96,
        )
        handle = s3d.at(
            s3d.material(s3d.box(f"door_handle_{side}", 18, 18, 180), *CHROME),
            x=cx + (280 if side == "l" else -280),
            y=-314,
            z=440,
        )
        d_group = s3d.group(f"keg_door_group_{side}", st_l, st_r, rl_t, rl_b, gl, handle)
        parts.append(
            s3d.joint(
                jname,
                d_group,
                on=s3d.bbox(anchor_w, "-X-Y"),
                kind="revolute",
                axis=ax,
                range=(0, 105),
            )
        )

    return s3d.assembly("bar_back_keg_cooler", *parts)
