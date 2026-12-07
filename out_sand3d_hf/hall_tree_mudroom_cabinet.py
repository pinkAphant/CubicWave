"""Full-height entryway hall tree with coat hooks, bench drawers, and upper cabinets."""
import sand3d as s3d

BIRCH = ("birch", "#E4DDD0")
OAK = ("oak", "#A67A4B")
STEEL = ("steel", "#2E3237")
BRASS = ("brass", "#C89B3C")

W, D, H = 1160, 440, 1980


def build():
    parts = []
    # Lower bench box (1160 x 440 x 480)
    b_bot = s3d.at(s3d.material(s3d.box("bench_bottom_plate", 1160, 440, 32), *BIRCH), x=0, y=0, z=0)
    b_back = s3d.at(s3d.material(s3d.box("bench_back_wall", 1152, 28, 418), *BIRCH), x=0, y=206, z=32)
    b_l = s3d.at(s3d.material(s3d.box("bench_side_left", 28, 412, 418), *BIRCH), x=-566, y=-10, z=32)
    b_r = s3d.at(s3d.material(s3d.box("bench_side_right", 28, 412, 418), *BIRCH), x=566, y=-10, z=32)
    b_div = s3d.at(s3d.material(s3d.box("bench_center_divider", 24, 412, 418), *BIRCH), x=0, y=-10, z=32)
    seat = s3d.at(s3d.material(s3d.box("oak_bench_seat", 1160, 440, 32), *OAK), x=0, y=0, z=448)
    parts.extend([b_bot, b_back, b_l, b_r, b_div, seat])

    # Vertical beadboard backboard (z=480..1580) + side pilasters + 5 double steel coat hooks
    backboard = s3d.at(s3d.material(s3d.box("beadboard_back_panel", 1152, 32, 1100), *BIRCH), x=0, y=204, z=480)
    post_l = s3d.at(s3d.material(s3d.box("halltree_post_left", 36, 220, 1100), *BIRCH), x=-562, y=108, z=480)
    post_r = s3d.at(s3d.material(s3d.box("halltree_post_right", 36, 220, 1100), *BIRCH), x=562, y=108, z=480)
    parts.extend([backboard, post_l, post_r])

    for h_i in range(5):
        hx = -420 + h_i * 210
        hook_base = s3d.at(s3d.material(s3d.box(f"coat_hook_{h_i+1}", 22, 42, 48), *STEEL), x=hx, y=172, z=1420)
        parts.append(hook_base)

    # Upper overhead cabinet box (1160 x 320 x 400 at z=1580..1980, back flush at y=+220 -> y=60..220)
    u_bot = s3d.at(s3d.material(s3d.box("upper_cab_bottom", 1160, 320, 28), *BIRCH), x=0, y=60, z=1580)
    u_top = s3d.at(s3d.material(s3d.box("upper_cab_top", 1160, 320, 32), *BIRCH), x=0, y=60, z=1948)
    u_back = s3d.at(s3d.material(s3d.box("upper_cab_back", 1152, 24, 340), *BIRCH), x=0, y=208, z=1608)
    u_l = s3d.at(s3d.material(s3d.box("upper_cab_left", 28, 296, 340), *BIRCH), x=-566, y=50, z=1608)
    u_r = s3d.at(s3d.material(s3d.box("upper_cab_right", 28, 296, 340), *BIRCH), x=566, y=50, z=1608)
    parts.extend([u_bot, u_top, u_back, u_l, u_r])

    # Two sliding shoe drawers (`bench_drawer_l`, `bench_drawer_r`)
    for side, dx, jname in (("left", -282, "bench_drawer_l"), ("right", 282, "bench_drawer_r")):
        d_bin = s3d.at(s3d.material(s3d.box(f"shoe_drawer_bin_{side}", 510, 380, 300), *BIRCH), x=dx, y=-10, z=42)
        d_front = s3d.at(s3d.material(s3d.box(f"shoe_drawer_front_{side}", 544, 24, 410), *BIRCH), x=dx, y=-194, z=34)
        d_pull = s3d.at(s3d.material(s3d.box(f"shoe_drawer_pull_{side}", 140, 18, 18), *BRASS), x=dx, y=-212, z=240)
        d_grp = s3d.group(f"bench_drawer_{side}_group", d_bin, d_front, d_pull)
        parts.append(s3d.joint(jname, d_grp, on=s3d.bbox(b_bot, "-Y"), kind="prismatic", axis="-Y", range=(0, 300)))

    # Twin hinged upper doors (`upper_door_l`, `upper_door_r`)
    for side, dx, jname, axis, anchor in (
        ("left", -276, "upper_door_l", "-Z", u_l),
        ("right", 276, "upper_door_r", "Z", u_r),
    ):
        dp = s3d.at(s3d.material(s3d.box(f"upper_door_panel_{side}", 544, 22, 336), *BIRCH), x=dx, y=-92, z=1610)
        dk = s3d.at(s3d.material(s3d.box(f"upper_door_knob_{side}", 18, 18, 18), *BRASS), x=dx + (220 if side == "left" else -220), y=-108, z=1700)
        d_grp = s3d.group(f"upper_door_{side}_group", dp, dk)
        parts.append(s3d.joint(jname, d_grp, on=s3d.bbox(anchor, "-Y"), kind="revolute", axis=axis, range=(0, 100)))

    return s3d.assembly("hall_tree_mudroom_cabinet", *parts)
