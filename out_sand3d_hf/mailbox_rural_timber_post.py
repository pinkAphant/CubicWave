"""mailbox_rural_timber_post — classic American rural arched steel mailbox on a pine timber post (360x620x1280 mm).

110x110 `pine` (#B08A52) post (z=6..1020, rooted through a cast `concrete` (#9A9A94) soil
collar), horizontal pine mounting arm shelf (360x620, z=980..1040) with a 45 deg diagonal pine
knee brace. Hollow arched `brushed_steel` (#AEB4BA) tunnel mailbox (210x520x240, z=1040..1280,
14 mm walls, open front cavity) with a REAL pull-down arched galvanized door + latch tab
(s3d.joint('door_hinge', axis='X', range=(0, 105))) and a REAL red `painted_metal` (#C03A30)
L-shaped flag pivoting via s3d.joint('flag_hinge', axis='X', range=(0, 90)).
"""
import math

import sand3d as s3d

BOX_W, BOX_D, BOX_H = 210, 520, 240
BOX_Z0 = 1040

CONCRETE = ("concrete", "#9A9A94")
PINE = ("pine", "#B08A52")
STEEL = ("brushed_steel", "#AEB4BA")
RED = ("painted_metal", "#C03A30")


def arch_profile(w_half, spring):
    pts = [(-w_half, 0), (w_half, 0), (w_half, spring)]
    r = w_half
    for k in range(1, 8):
        a = math.pi * k / 8.0
        pts.append((r * math.cos(a), spring + r * math.sin(a)))
    pts.append((-w_half, spring))
    return s3d.poly(pts)


def mailbox_body():
    outer = s3d.extrude("mailbox_body_shell", arch_profile(105, 135), BOX_D)
    outer = s3d.at(outer, rx=90, y=BOX_D / 2, z=BOX_Z0)
    inner = s3d.extrude("mailbox_body_well", arch_profile(91, 135), BOX_D - 14)
    inner = s3d.at(inner, rx=90, y=BOX_D / 2 - 14, z=BOX_Z0 + 14)
    return s3d.material(s3d.cut(outer, inner), *STEEL)


def mailbox_door():
    panel = s3d.extrude("mailbox_door_panel", arch_profile(98, 128), 16)
    panel = s3d.at(panel, rx=90, y=-BOX_D / 2 + 2, z=BOX_Z0 + 8)
    tab = s3d.at(s3d.box("mailbox_door_latch_tab", 50, 14, 26), y=-BOX_D / 2 - 8, z=BOX_Z0 + 160)
    return s3d.group("mailbox_door_leaf",
                     s3d.material(panel, *STEEL),
                     s3d.material(tab, *RED))


def build():
    collar = s3d.at(s3d.box("soil_collar", 240, 240, 86), z=0)
    collar = s3d.cut(collar, s3d.at(s3d.box("soil_collar_bore", 106, 106, 100), z=-5))
    collar = s3d.material(collar, *CONCRETE)

    post = s3d.material(s3d.at(s3d.box("timber_post", 110, 110, 1014), z=6), *PINE)
    shelf = s3d.material(s3d.at(s3d.box("mounting_arm_shelf", 360, 620, 60), z=980), *PINE)
    brace = s3d.at(s3d.box("knee_brace", 70, 70, 320), y=60, z=740, rx=-45)
    brace = s3d.material(brace, *PINE)

    body = mailbox_body()
    door = mailbox_door()
    s3d.joint("door_hinge", door, on=s3d.bbox(body, "-Z-Y"),
              kind="revolute", axis="X", range=(0, 105))

    boss = s3d.material(s3d.at(s3d.box("flag_boss", 16, 50, 50), x=BOX_W / 2 + 8, z=BOX_Z0 + 110), *STEEL)
    arm = s3d.at(s3d.box("flag_arm", 12, 22, 106), x=BOX_W / 2 + 17, z=BOX_Z0 + 120)
    paddle = s3d.at(s3d.box("flag_paddle", 16, 66, 54), x=BOX_W / 2 + 17, y=-26, z=BOX_Z0 + 180)
    flag = s3d.group("mailbox_flag",
                     s3d.material(arm, *RED),
                     s3d.material(paddle, *RED))
    s3d.joint("flag_hinge", flag, on=s3d.bbox(boss, "+X+Z"),
              kind="revolute", axis="X", range=(0, 90))

    return s3d.assembly("mailbox_rural_timber_post",
                        collar, post, shelf, brace, body, door, boss, flag)
