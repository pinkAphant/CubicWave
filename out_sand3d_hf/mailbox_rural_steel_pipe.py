"""mailbox_rural_steel_pipe — weathered blue rural mailbox on a galvanized steel pipe post (320x580x1260 mm).

Cast `concrete` (#9A9A94) anchor footing, 8-facet galvanized `steel` (#8A9096) pipe post
(d=78, z=8..1004, rooted through the footing) with a welded saddle plate, a hollow arched
faded-blue `painted_metal` (#3E6C9E) tunnel mailbox (210x564x240, z=1020..1260) with a REAL
pull-down front door (s3d.joint('door_hinge', axis='X', range=(0, 105))) and a pivoting red
`painted_metal` (#C03A30) side flag (s3d.joint('flag_hinge', axis='X', range=(0, 90))), plus a
yellow `plastic` (#E4C33C) newspaper tube slung underneath the saddle.
"""
import math

import sand3d as s3d

BOX_W, BOX_D, BOX_H = 210, 564, 240
BOX_Z0 = 1020

CONCRETE = ("concrete", "#9A9A94")
STEEL = ("steel", "#8A9096")
BLUE = ("painted_metal", "#3E6C9E")
RED = ("painted_metal", "#C03A30")
YELLOW = ("plastic", "#E4C33C")


def arch_profile(w_half, spring):
    """Arched tunnel cross-section polygon: (x, h) points, h measured up from the floor."""
    pts = [(-w_half, 0), (w_half, 0), (w_half, spring)]
    r = w_half
    for k in range(1, 8):
        a = math.pi * k / 8.0
        pts.append((r * math.cos(a), spring + r * math.sin(a)))
    pts.append((-w_half, spring))
    return s3d.poly(pts)


def mailbox_body():
    # profile (x, h) extruded then rx=90 so the tunnel runs along Y, arch rises along +Z
    outer = s3d.extrude("mailbox_body_shell", arch_profile(105, 135), BOX_D)
    outer = s3d.at(outer, rx=90, y=BOX_D / 2, z=BOX_Z0)
    inner = s3d.extrude("mailbox_body_well", arch_profile(91, 135), BOX_D - 14)
    inner = s3d.at(inner, rx=90, y=BOX_D / 2 - 14, z=BOX_Z0 + 14)
    return s3d.material(s3d.cut(outer, inner), *BLUE)


def mailbox_door():
    panel = s3d.extrude("mailbox_door_panel", arch_profile(98, 128), 16)
    panel = s3d.at(panel, rx=90, y=-BOX_D / 2 + 2, z=BOX_Z0 + 8)
    tab = s3d.at(s3d.box("mailbox_door_latch_tab", 50, 14, 26), y=-BOX_D / 2 - 8, z=BOX_Z0 + 160)
    return s3d.group("mailbox_door_leaf",
                     s3d.material(panel, *BLUE),
                     s3d.material(tab, *STEEL))


def build():
    footing = s3d.material(s3d.at(s3d.box("post_footing", 320, 320, 116), z=0), *CONCRETE)
    with s3d.facets(8):
        pipe = s3d.material(s3d.at(s3d.cylinder("steel_pipe_post", 78, 996), z=8), *STEEL)
    saddle = s3d.material(s3d.at(s3d.box("saddle_plate", 240, 320, 16), z=1004), *STEEL)

    body = mailbox_body()
    door = mailbox_door()
    s3d.joint("door_hinge", door, on=s3d.bbox(body, "-Z-Y"),
              kind="revolute", axis="X", range=(0, 105))

    boss = s3d.material(s3d.at(s3d.box("flag_boss", 16, 50, 50), x=BOX_W / 2 + 8, z=BOX_Z0 + 110), *BLUE)
    arm = s3d.at(s3d.box("flag_arm", 12, 22, 106), x=BOX_W / 2 + 17, z=BOX_Z0 + 120)
    paddle = s3d.at(s3d.box("flag_paddle", 16, 66, 54), x=BOX_W / 2 + 17, y=-26, z=BOX_Z0 + 180)
    flag = s3d.group("mailbox_flag",
                     s3d.material(arm, *RED),
                     s3d.material(paddle, *RED))
    s3d.joint("flag_hinge", flag, on=s3d.bbox(boss, "+X+Z"),
              kind="revolute", axis="X", range=(0, 90))

    with s3d.facets(8):
        np_tube = s3d.material(
            s3d.at(s3d.tube("newspaper_tube", 150, 120, 240), y=-40, z=940, rx=90), *YELLOW)

    return s3d.assembly("mailbox_rural_steel_pipe",
                        footing, pipe, saddle, body, door, boss, flag, np_tube)
