"""mailbox_rural_twin_rack — country-road T-post dual rural mailbox rack with FOUR real joints (880x600x1280 mm).

Sturdy `oak` (#7A5230) 120x120 center post (z=0..1000) with twin diagonal `pine` (#B08A52)
knee braces supporting an 880 mm-wide pine crossbeam plank (z=980..1040). Left mailbox
(x=-220) in `brushed_steel` (#AEB4BA) and right mailbox (x=+220) in faded crimson
`painted_metal` (#9E3A34), both hollow arched shells with real pull-down front doors
(left_door_hinge / right_door_hinge, axis='X', range=(0, 105)) and pivoting red side flags
(left_flag_hinge / right_flag_hinge, axis='X', range=(0, 90)).
"""
import math

import sand3d as s3d

BOX_W, BOX_D, BOX_H = 210, 584, 240
BOX_Z0 = 1040
X_L, X_R = -220, 220

OAK = ("oak", "#7A5230")
PINE = ("pine", "#B08A52")
STEEL = ("brushed_steel", "#AEB4BA")
CRIMSON = ("painted_metal", "#9E3A34")
RED = ("painted_metal", "#C03A30")


def arch_profile(w_half, spring):
    pts = [(-w_half, 0), (w_half, 0), (w_half, spring)]
    r = w_half
    for k in range(1, 8):
        a = math.pi * k / 8.0
        pts.append((r * math.cos(a), spring + r * math.sin(a)))
    pts.append((-w_half, spring))
    return s3d.poly(pts)


def mailbox_body(name, x0, mat):
    outer = s3d.extrude(f"{name}_shell", arch_profile(105, 135), BOX_D)
    outer = s3d.at(outer, rx=90, x=x0, y=BOX_D / 2, z=BOX_Z0)
    inner = s3d.extrude(f"{name}_well", arch_profile(91, 135), BOX_D - 14)
    inner = s3d.at(inner, rx=90, x=x0, y=BOX_D / 2 - 14, z=BOX_Z0 + 14)
    return s3d.material(s3d.cut(outer, inner), *mat)


def mailbox_door(name, x0, mat):
    panel = s3d.extrude(f"{name}_panel", arch_profile(98, 128), 16)
    panel = s3d.at(panel, rx=90, x=x0, y=-BOX_D / 2 + 2, z=BOX_Z0 + 8)
    tab = s3d.at(s3d.box(f"{name}_latch_tab", 50, 14, 26), x=x0, y=-BOX_D / 2 - 8, z=BOX_Z0 + 160)
    return s3d.group(f"{name}_leaf",
                     s3d.material(panel, *mat),
                     s3d.material(tab, *STEEL))


def mailbox_flag(name, x0, body_mat):
    boss = s3d.material(s3d.at(s3d.box(f"{name}_boss", 16, 50, 50), x=x0 + BOX_W / 2 + 8, z=BOX_Z0 + 110), *body_mat)
    arm = s3d.at(s3d.box(f"{name}_arm", 12, 22, 106), x=x0 + BOX_W / 2 + 17, z=BOX_Z0 + 120)
    paddle = s3d.at(s3d.box(f"{name}_paddle", 16, 66, 54), x=x0 + BOX_W / 2 + 17, y=-26, z=BOX_Z0 + 180)
    flag = s3d.group(f"{name}_leaf_flag",
                     s3d.material(arm, *RED),
                     s3d.material(paddle, *RED))
    return boss, flag


def build():
    post = s3d.material(s3d.at(s3d.box("rack_center_post", 120, 120, 1000), z=0), *OAK)
    beam = s3d.material(s3d.at(s3d.box("rack_crossbeam", 880, 140, 60), z=980), *PINE)
    brace_l = s3d.material(
        s3d.at(s3d.box("rack_knee_brace_l", 70, 70, 300), x=-80, z=780, ry=-45), *PINE)
    brace_r = s3d.material(
        s3d.at(s3d.box("rack_knee_brace_r", 70, 70, 300), x=80, z=780, ry=45), *PINE)

    body_l = mailbox_body("mailbox_left", X_L, STEEL)
    door_l = mailbox_door("mailbox_left_door", X_L, STEEL)
    s3d.joint("left_door_hinge", door_l, on=s3d.bbox(body_l, "-Z-Y"),
              kind="revolute", axis="X", range=(0, 105))
    boss_l, flag_l = mailbox_flag("flag_left", X_L, STEEL)
    s3d.joint("left_flag_hinge", flag_l, on=s3d.bbox(boss_l, "+X+Z"),
              kind="revolute", axis="X", range=(0, 90))

    body_r = mailbox_body("mailbox_right", X_R, CRIMSON)
    door_r = mailbox_door("mailbox_right_door", X_R, CRIMSON)
    s3d.joint("right_door_hinge", door_r, on=s3d.bbox(body_r, "-Z-Y"),
              kind="revolute", axis="X", range=(0, 105))
    boss_r, flag_r = mailbox_flag("flag_right", X_R, CRIMSON)
    s3d.joint("right_flag_hinge", flag_r, on=s3d.bbox(boss_r, "+X+Z"),
              kind="revolute", axis="X", range=(0, 90))

    return s3d.assembly("mailbox_rural_twin_rack",
                        post, beam, brace_l, brace_r,
                        body_l, door_l, boss_l, flag_l,
                        body_r, door_r, boss_r, flag_r)
