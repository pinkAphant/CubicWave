"""kit_bread_box_rolltop — retro oak roll-top bread box with hinged birch lid."""
import math
import sand3d as s3d

OAK = ("oak", "#AD7F4A")
BIRCH = ("birch", "#D7B482")
BRASS = ("brass", "#D8AB4C")

W, D, H = 380, 260, 190
RC = 172.0          # roll arc radius
CY0, CZ0 = 42.0, 12.0   # arc centre (world y, z): front-bottom at (CY0-RC, CZ0)


def _arc(r, reverse=False):
    angs = range(270, 179, -15) if reverse else range(180, 271, 15)
    return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
            for a in angs]


def build():
    parts = []
    floor = s3d.at(s3d.box("box_floor_slab", W, D, 12), z=0)
    parts.append(s3d.material(floor, *OAK))
    # rear panel and top ledge inset from the cheek outer faces
    rear = s3d.at(s3d.box("rear_panel", W - 40, 12, H - 12), y=D / 2 - 6, z=12)
    parts.append(s3d.material(rear, *OAK))
    ledge = s3d.at(s3d.box("top_flat_ledge", W - 28, 72, 10),
                   y=D / 2 - 12 - 36, z=H - 12)
    parts.append(s3d.material(ledge, *OAK))

    # side cheeks: quarter-arch corner left in vertical slabs
    for sx in (-1, 1):
        cutter = s3d.at(s3d.cylinder("cheek_arch_cutter", 332, 30),
                        y=CY0, z=CZ0)
        cutter = s3d.at(cutter, ry=90)
        cutter = s3d.at(cutter, x=sx * (W / 2 - 12))
        cheek = s3d.at(s3d.box(f"side_cheek_{sx}", 12, D, H - 12),
                       x=sx * (W / 2 - 6), z=12)
        cheek = s3d.cut(cheek, cutter)
        parts.append(s3d.material(cheek, *OAK))

    # curved roll lid: quarter annulus, profile (x=depth-from-centre, y=height)
    prof = s3d.poly(_arc(RC) + _arc(RC - 10, reverse=True))
    lid = s3d.extrude("roll_top_lid", prof, W - 48)
    lid = s3d.at(lid, ry=90)          # profile x -> world -z, extrusion -> x
    lid = s3d.at(lid, x=-(W - 48) / 2, y=CY0, z=CZ0)
    lid = s3d.material(lid, *BIRCH)
    # brass pull knob seated on the curved lid face
    knob = s3d.at(s3d.cylinder("brass_pull_knob", 28, 18), x=0, y=-100, z=88)
    knob = s3d.material(knob, *BRASS)
    lid_grp = s3d.group("lid_hinge_leaf", lid, knob)
    s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(rear, "-Y+Z"),
              kind="revolute", axis="X", range=(0, 85))
    parts.append(lid_grp)
    return s3d.assembly("kit_bread_box_rolltop", *parts)
