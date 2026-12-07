"""Tall brushed_steel soup stockpot (290x240x250mm) with lid_lift joint."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C3C8CE")
CHROME = ("chrome", "#DCE1E6")


def build():
    with s3d.facets(16):
        pot_outer = s3d.cylinder("stockpot_outer", 240, 195)
        pot_cut = s3d.at(s3d.cylinder("stockpot_cavity_cut", 214, 185), x=0, y=0, z=12)
        pot_body = s3d.at(s3d.material(s3d.cut(pot_outer, pot_cut), *STEEL), x=0, y=0, z=0)

    # Paired riveted chrome side loop handles spanning 290mm wide (offset faces to avoid coplanar z-fighting)
    parts = [pot_body]
    for side, sx in [("left", -120), ("right", 120)]:
        sign = -1 if sx < 0 else 1
        top_arm = s3d.at(
            s3d.material(s3d.box(f"handle_top_{side}", 24, 58, 12), *CHROME),
            x=sx + sign * 8,
            y=0,
            z=154,
        )
        bot_arm = s3d.at(
            s3d.material(s3d.box(f"handle_bot_{side}", 24, 58, 12), *CHROME),
            x=sx + sign * 8,
            y=0,
            z=124,
        )
        grip = s3d.at(
            s3d.material(s3d.box(f"handle_grip_{side}", 12, 68, 48), *CHROME),
            x=sx + sign * 19,
            y=0,
            z=121,
        )
        parts.extend([top_arm, bot_arm, grip])

    # Domed steel lid with arched chrome handle on prismatic joint lid_lift
    with s3d.facets(16):
        lid_rim = s3d.at(
            s3d.material(s3d.cylinder("stockpot_lid_rim", 244, 14), *STEEL),
            x=0,
            y=0,
            z=195,
        )
        lid_dome = s3d.at(
            s3d.material(s3d.cone("stockpot_lid_dome", 224, 18, d2=140), *STEEL),
            x=0,
            y=0,
            z=209,
        )

    lid_post_l = s3d.at(
        s3d.material(s3d.box("lid_arch_post_l", 12, 12, 20), *CHROME),
        x=-34,
        y=0,
        z=225,
    )
    lid_post_r = s3d.at(
        s3d.material(s3d.box("lid_arch_post_r", 12, 12, 20), *CHROME),
        x=34,
        y=0,
        z=225,
    )
    lid_bar = s3d.at(
        s3d.material(s3d.box("lid_arch_bar", 84, 16, 12), *CHROME),
        x=0,
        y=0,
        z=238,
    )

    lid_grp = s3d.group("stockpot_lid_group", lid_rim, lid_dome, lid_post_l, lid_post_r, lid_bar)
    s3d.joint(
        "lid_lift",
        lid_grp,
        on=s3d.bbox(pot_body, "+Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 140),
    )

    return s3d.assembly("kit_stockpot_lidded", *parts, lid_grp)
