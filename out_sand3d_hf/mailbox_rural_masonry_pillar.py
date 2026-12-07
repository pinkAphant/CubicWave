"""mailbox_rural_masonry_pillar — suburban concrete-and-rock pillar mailbox (560x620x1420 mm).

Stacked faceted `rock` (#7A7468) pier (520x520, z=0..1300) with proud bond-course bands,
topped by a beveled overhanging `concrete` (#9A9A94) stepped pyramid cap (z=1300..1420).
A genuine through-cavity tunnel (z=960..1210) houses a recessed black `painted_metal` (#20232A)
mailbox liner with a real pull-down front door + brass knob (s3d.joint('door_hinge', axis='X',
range=(0, 100))) and a side-mounted pivoting `brass` (#C89B4A) flag
(s3d.joint('flag_hinge', axis='X', range=(0, 90))).
"""
import sand3d as s3d

P = 520          # pier width/depth
PIER_H = 1300
OPEN_Z0, OPEN_Z1 = 960, 1210

ROCK = ("rock", "#7A7468")
ROCK_D = ("rock", "#615C52")
CONCRETE = ("concrete", "#9A9A94")
BLACK = ("painted_metal", "#20232A")
BRASS = ("brass", "#C89B4A")


def build():
    pier = s3d.at(s3d.box("pillar_pier", P, P, PIER_H), z=0)
    tunnel = s3d.at(s3d.box("pillar_tunnel_cut", 340, P + 40, OPEN_Z1 - OPEN_Z0), z=OPEN_Z0)
    pier = s3d.cut(pier, tunnel)
    pier = s3d.material(pier, *ROCK)

    bands = []
    for i, z0 in enumerate((320, 640, 900, 1230)):
        b = s3d.at(s3d.box(f"pier_course_band_{i + 1}", P + 24, P + 24, 40), z=z0)
        bands.append(s3d.material(b, *ROCK_D))

    cap1 = s3d.material(s3d.at(s3d.box("pillar_cap_lower", 560, 620, 40), z=PIER_H), *CONCRETE)
    cap2 = s3d.material(s3d.at(s3d.box("pillar_cap_mid", 420, 480, 40), z=PIER_H + 40), *CONCRETE)
    cap3 = s3d.material(s3d.at(s3d.box("pillar_cap_top", 280, 340, 40), z=PIER_H + 80), *CONCRETE)

    # recessed liner, embedded 2 mm into the tunnel walls/floor, front flange proud of the face
    liner = s3d.at(s3d.box("mailbox_liner", 344, 516, 210), y=-18, z=OPEN_Z0 - 2)
    liner = s3d.cut(liner, s3d.at(s3d.box("mailbox_liner_well", 300, 500, 170), y=-36, z=OPEN_Z0 + 18))
    liner = s3d.material(liner, *BLACK)

    # pull-down front door with brass knob, hinged at the tunnel floor front edge
    door_panel = s3d.at(s3d.box("mailbox_door", 320, 16, 200), y=-284, z=OPEN_Z0 - 2)
    knob = s3d.at(s3d.box("mailbox_door_knob", 40, 18, 30), y=-301, z=OPEN_Z0 + 80)
    door = s3d.group("mailbox_door_leaf",
                     s3d.material(door_panel, *BLACK),
                     s3d.material(knob, *BRASS))
    s3d.joint("door_hinge", door, on=s3d.bbox(liner, "-Z-Y"),
              kind="revolute", axis="X", range=(0, 100))

    # side-mounted pivoting brass flag on a boss on the +X pier face
    boss = s3d.material(s3d.at(s3d.box("flag_boss", 16, 60, 60), x=268, z=OPEN_Z1 - 90), *BLACK)
    arm = s3d.at(s3d.box("flag_arm", 12, 22, 106), x=272, z=1140)
    paddle = s3d.at(s3d.box("flag_paddle", 16, 66, 54), x=266, y=-26, z=1240)
    flag = s3d.group("mailbox_flag",
                     s3d.material(arm, *BRASS),
                     s3d.material(paddle, *BRASS))
    s3d.joint("flag_hinge", flag, on=s3d.bbox(boss, "+X+Z"),
              kind="revolute", axis="X", range=(0, 90))

    return s3d.assembly("mailbox_rural_masonry_pillar",
                        pier, *bands, cap1, cap2, cap3, liner, door, boss, flag)
