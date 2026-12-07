"""Mid-century walnut dining sideboard buffet with sliding doors and 3 center drawers."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3B22")
BRASS = ("brass", "#C89E44")

W, D, H = 1620, 460, 820


def build():
    parts = []
    # Four tapered walnut legs (z=0..182, flat at z=0)
    for idx, (lx, ly) in enumerate(((-730, -165), (730, -165), (-730, 165), (730, 165))):
        bot_s = s3d.at(s3d.rect(28, 28), z=0)
        top_s = s3d.at(s3d.rect(44, 44), z=184)
        leg = s3d.at(s3d.material(s3d.loft(f"splayed_leg_{idx+1}", bot_s, top_s), *WALNUT), x=lx, y=ly)
        parts.append(leg)

    # Wide carcass (1620 x 460 x 640 at z=180..820)
    bot = s3d.at(s3d.material(s3d.box("carcass_bottom", 1620, 460, 28), *WALNUT), x=0, y=0, z=180)
    top = s3d.at(s3d.material(s3d.box("carcass_top", 1620, 460, 28), *WALNUT), x=0, y=0, z=792)
    back = s3d.at(s3d.material(s3d.box("carcass_back", 1612, 24, 588), *WALNUT), x=0, y=218, z=206)
    side_l = s3d.at(s3d.material(s3d.box("carcass_left", 28, 432, 588), *WALNUT), x=-796, y=-10, z=206)
    side_r = s3d.at(s3d.material(s3d.box("carcass_right", 28, 432, 588), *WALNUT), x=796, y=-10, z=206)
    div_l = s3d.at(s3d.material(s3d.box("center_divider_left", 24, 432, 588), *WALNUT), x=-252, y=-10, z=206)
    div_r = s3d.at(s3d.material(s3d.box("center_divider_right", 24, 432, 588), *WALNUT), x=252, y=-10, z=206)
    parts.extend([bot, top, back, side_l, side_r, div_l, div_r])

    # Flanking dish cabinet shelves
    for side, sx in (("left", -524), ("right", 524)):
        shelf = s3d.at(s3d.material(s3d.box(f"dish_shelf_{side}", 516, 390, 20), *WALNUT), x=sx, y=10, z=490)
        parts.append(shelf)

    # 3 sliding linen/flatware drawers in center 480 mm column (`drawer_1`..`drawer_3`)
    for d_i, dz in enumerate((212, 404, 596)):
        d_box = s3d.at(s3d.material(s3d.box(f"drawer_bin_{d_i+1}", 456, 400, 140), *WALNUT), x=0, y=-10, z=dz + 12)
        d_front = s3d.at(s3d.material(s3d.box(f"drawer_front_{d_i+1}", 476, 22, 182), *WALNUT), x=0, y=-204, z=dz)
        d_pull = s3d.at(s3d.material(s3d.box(f"drawer_pull_{d_i+1}", 120, 16, 16), *BRASS), x=0, y=-220, z=dz + 84)
        d_grp = s3d.group(f"center_drawer_{d_i+1}_group", d_box, d_front, d_pull)
        parts.append(s3d.joint(f"drawer_{d_i+1}", d_grp, on=s3d.bbox(bot, "-Y"), kind="prismatic", axis="-Y", range=(0, 320)))

    # Flanking grooved sliding walnut doors (`door_slide_l`, `door_slide_r`)
    for side, dx, jname, axis, anchor in (
        ("left", -524, "door_slide_l", "X", side_l),
        ("right", 524, "door_slide_r", "-X", side_r),
    ):
        door_p = s3d.at(s3d.material(s3d.box(f"sliding_door_{side}", 518, 22, 580), *WALNUT), x=dx, y=-204, z=210)
        door_g = s3d.at(s3d.material(s3d.box(f"door_pull_{side}", 18, 16, 96), *BRASS), x=dx + (180 if side == "left" else -180), y=-220, z=450)
        d_grp = s3d.group(f"sliding_door_{side}_group", door_p, door_g)
        parts.append(s3d.joint(jname, d_grp, on=s3d.bbox(anchor, "-Y"), kind="prismatic", axis=axis, range=(0, 480)))

    return s3d.assembly("sideboard_buffet_walnut", *parts)
