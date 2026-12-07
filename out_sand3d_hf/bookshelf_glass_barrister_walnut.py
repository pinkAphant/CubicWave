"""Tall walnut bookcase with twin mullioned glass doors."""
import sand3d as s3d

WALNUT = ("walnut", "#54351F")
GLASS = ("glass", "#DCE8EE")
BRASS = ("brass", "#CAA03D")

W, D, H = 960, 380, 1920


def build():
    parts = []
    # Plinth base (z=0..90) + cornice crown (z=1830..1920)
    plinth = s3d.at(s3d.material(s3d.box("walnut_plinth_base", 960, 380, 90), *WALNUT), x=0, y=0, z=0)
    crown = s3d.at(s3d.material(s3d.box("walnut_cornice_crown", 960, 380, 90), *WALNUT), x=0, y=0, z=1830)
    back = s3d.at(s3d.material(s3d.box("bookcase_back_panel", 912, 24, 1744), *WALNUT), x=0, y=170, z=88)
    side_l = s3d.at(s3d.material(s3d.box("bookcase_side_left", 32, 356, 1744), *WALNUT), x=-456, y=-4, z=88)
    side_r = s3d.at(s3d.material(s3d.box("bookcase_side_right", 32, 356, 1744), *WALNUT), x=456, y=-4, z=88)
    parts.extend([plinth, crown, back, side_l, side_r])

    # Four interior shelves (shelf tops at z=110, 525, 940, 1355)
    for sz in (90, 505, 920, 1335):
        shelf = s3d.at(s3d.material(s3d.box(f"interior_shelf_{sz}", 880, 320, 20), *WALNUT), x=0, y=10, z=sz)
        parts.append(shelf)

    # Twin walnut-framed clear glass doors with horizontal muntin bars and brass knobs
    for side, dx, jname, axis, anchor in (
        ("left", -222, "glass_door_l", "-Z", side_l),
        ("right", 222, "glass_door_r", "Z", side_r),
    ):
        st_l = s3d.at(s3d.material(s3d.box(f"door_stile_outer_{side}", 48, 22, 1732), *WALNUT), x=dx - 194, y=-158, z=94)
        st_r = s3d.at(s3d.material(s3d.box(f"door_stile_inner_{side}", 48, 22, 1732), *WALNUT), x=dx + 194, y=-158, z=94)
        rl_b = s3d.at(s3d.material(s3d.box(f"door_rail_bot_{side}", 340, 22, 56), *WALNUT), x=dx, y=-158, z=94)
        rl_t = s3d.at(s3d.material(s3d.box(f"door_rail_top_{side}", 340, 22, 56), *WALNUT), x=dx, y=-158, z=1770)
        gl = s3d.at(s3d.material(s3d.box(f"door_glass_pane_{side}", 340, 12, 1620), *GLASS), x=dx, y=-158, z=150)
        m1 = s3d.at(s3d.material(s3d.box(f"door_muntin_1_{side}", 332, 24, 22), *WALNUT), x=dx, y=-158, z=505)
        m2 = s3d.at(s3d.material(s3d.box(f"door_muntin_2_{side}", 332, 24, 22), *WALNUT), x=dx, y=-158, z=920)
        m3 = s3d.at(s3d.material(s3d.box(f"door_muntin_3_{side}", 332, 24, 22), *WALNUT), x=dx, y=-158, z=1335)
        kx = dx + (180 if side == "left" else -180)
        knob = s3d.at(s3d.material(s3d.box(f"door_brass_knob_{side}", 20, 20, 20), *BRASS), x=kx, y=-176, z=930)
        d_grp = s3d.group(f"barrister_door_{side}_group", st_l, st_r, rl_b, rl_t, gl, m1, m2, m3, knob)
        parts.append(s3d.joint(jname, d_grp, on=s3d.bbox(anchor, "-Y"), kind="revolute", axis=axis, range=(0, 105)))

    return s3d.assembly("bookshelf_glass_barrister_walnut", *parts)
