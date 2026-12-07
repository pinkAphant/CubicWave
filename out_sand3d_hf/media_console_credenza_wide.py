"""Wide mid-century walnut media credenza with hairpin base, doors, and center drawers."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3B22")
STEEL = ("steel", "#2D3136")
BRUSHED = ("brushed_steel", "#A4ACB2")

W, D, H = 1860, 480, 580


def build():
    parts = []
    # Steel hairpin sled base at z=0..140
    for side, sx in (("left", -820), ("right", 820)):
        sled_b = s3d.at(s3d.material(s3d.box(f"sled_runner_{side}", 24, 420, 20), *STEEL), x=sx, y=0, z=0)
        leg_f = s3d.at(s3d.material(s3d.box(f"sled_leg_f_{side}", 24, 24, 126), *STEEL), x=sx, y=-180, z=18)
        leg_b = s3d.at(s3d.material(s3d.box(f"sled_leg_b_{side}", 24, 24, 126), *STEEL), x=sx, y=180, z=18)
        parts.extend([sled_b, leg_f, leg_b])
    tie_bar = s3d.at(s3d.material(s3d.box("sled_center_tie", 1620, 24, 20), *STEEL), x=0, y=0, z=18)
    parts.append(tie_bar)

    # Walnut carcass (1860 x 480 x 440 at z=140..580)
    bot = s3d.at(s3d.material(s3d.box("credenza_bottom", 1860, 480, 26), *WALNUT), x=0, y=0, z=140)
    top = s3d.at(s3d.material(s3d.box("credenza_top", 1860, 480, 26), *WALNUT), x=0, y=0, z=554)
    back = s3d.at(s3d.material(s3d.box("credenza_back", 1852, 24, 392), *WALNUT), x=0, y=228, z=164)
    side_l = s3d.at(s3d.material(s3d.box("credenza_left", 26, 452, 392), *WALNUT), x=-917, y=-10, z=164)
    side_r = s3d.at(s3d.material(s3d.box("credenza_right", 26, 452, 392), *WALNUT), x=917, y=-10, z=164)
    div_l = s3d.at(s3d.material(s3d.box("bay_divider_left", 24, 452, 392), *WALNUT), x=-330, y=-10, z=164)
    div_r = s3d.at(s3d.material(s3d.box("bay_divider_right", 24, 452, 392), *WALNUT), x=330, y=-10, z=164)
    parts.extend([bot, top, back, side_l, side_r, div_l, div_r])

    # Interior shelves in left and right bays
    for side, sx in (("left", -624), ("right", 624)):
        shelf = s3d.at(s3d.material(s3d.box(f"bay_shelf_{side}", 560, 400, 20), *WALNUT), x=sx, y=10, z=340)
        parts.append(shelf)

    # Twin center drawers (`drawer_bottom`, `drawer_top`)
    for jname, dz in (("drawer_bottom", 168), ("drawer_top", 362)):
        db = s3d.at(s3d.material(s3d.box(f"{jname}_bin", 600, 420, 140), *WALNUT), x=0, y=-10, z=dz + 10)
        df = s3d.at(s3d.material(s3d.box(f"{jname}_front", 632, 22, 186), *WALNUT), x=0, y=-214, z=dz)
        dp = s3d.at(s3d.material(s3d.box(f"{jname}_pull", 160, 16, 16), *BRUSHED), x=0, y=-230, z=dz + 86)
        d_grp = s3d.group(f"{jname}_group", db, df, dp)
        parts.append(s3d.joint(jname, d_grp, on=s3d.bbox(bot, "-Y"), kind="prismatic", axis="-Y", range=(0, 310)))

    # Left & right hinged doors (`door_l`, `door_r`)
    for side, dx, jname, axis, anchor in (
        ("left", -624, "door_l", "-Z", side_l),
        ("right", 624, "door_r", "Z", side_r),
    ):
        dp = s3d.at(s3d.material(s3d.box(f"cabinet_door_{side}", 558, 22, 384), *WALNUT), x=dx, y=-214, z=168)
        dk = s3d.at(s3d.material(s3d.box(f"cabinet_pull_{side}", 18, 16, 80), *BRUSHED), x=dx + (220 if side == "left" else -220), y=-230, z=320)
        d_grp = s3d.group(f"credenza_door_{side}_group", dp, dk)
        parts.append(s3d.joint(jname, d_grp, on=s3d.bbox(anchor, "-Y"), kind="revolute", axis=axis, range=(0, 100)))

    return s3d.assembly("media_console_credenza_wide", *parts)
