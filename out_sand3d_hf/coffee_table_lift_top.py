"""Lift-top storage coffee table with hidden compartment, side drawer, and hinged top."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3B24")
BRASS = ("brass", "#C89B3C")

W, D, H = 1140, 600, 460


def build():
    parts = []
    # Four 110 mm legs at z=0..110
    for idx, (lx, ly) in enumerate(((-520, -250), (520, -250), (-520, 250), (520, 250))):
        leg = s3d.at(s3d.material(s3d.box(f"table_leg_{idx+1}", 48, 48, 114), *WALNUT), x=lx, y=ly, z=0)
        parts.append(leg)

    # Walnut carcass box (1140 x 600 x 310 at z=110..420) split into left storage bay and right drawer bay
    bot = s3d.at(s3d.material(s3d.box("carcass_bottom", 1140, 600, 26), *WALNUT), x=0, y=0, z=110)
    back = s3d.at(s3d.material(s3d.box("carcass_back", 1132, 26, 284), *WALNUT), x=0, y=287, z=136)
    side_l = s3d.at(s3d.material(s3d.box("carcass_left", 26, 572, 284), *WALNUT), x=-557, y=-10, z=136)
    side_r = s3d.at(s3d.material(s3d.box("carcass_right", 26, 572, 284), *WALNUT), x=557, y=-10, z=136)
    div = s3d.at(s3d.material(s3d.box("bay_divider", 26, 572, 284), *WALNUT), x=170, y=-10, z=136)
    front_l = s3d.at(s3d.material(s3d.box("left_bay_front", 704, 26, 284), *WALNUT), x=-194, y=-287, z=136)
    parts.extend([bot, back, side_l, side_r, div, front_l])

    # Fixed right top slab (400 x 600 x 40 at z=420..460)
    right_top = s3d.at(s3d.material(s3d.box("fixed_right_top", 400, 600, 40), *WALNUT), x=370, y=0, z=420)
    parts.append(right_top)

    # Left-and-center lift-top walnut slab (740 x 600 x 40 at z=420..460) hinged along +Y
    lift_slab = s3d.at(s3d.material(s3d.box("lift_top_slab", 736, 600, 40), *WALNUT), x=-202, y=0, z=420)
    parts.append(s3d.joint("lift_top_hinge", lift_slab, on=s3d.bbox(back, "+Z"), kind="revolute", axis="X", range=(0, 55)))

    # Right-side sliding drawer (`drawer_side`)
    dr_bin = s3d.at(s3d.material(s3d.box("side_drawer_bin", 336, 540, 220), *WALNUT), x=364, y=-10, z=140)
    dr_front = s3d.at(s3d.material(s3d.box("side_drawer_front", 358, 26, 280), *WALNUT), x=364, y=-272, z=138)
    dr_pull = s3d.at(s3d.material(s3d.box("side_drawer_pull", 110, 18, 18), *BRASS), x=364, y=-290, z=270)
    dr_grp = s3d.group("side_drawer_group", dr_bin, dr_front, dr_pull)
    parts.append(s3d.joint("drawer_side", dr_grp, on=s3d.bbox(bot, "-Y"), kind="prismatic", axis="-Y", range=(0, 320)))

    return s3d.assembly("coffee_table_lift_top", *parts)
