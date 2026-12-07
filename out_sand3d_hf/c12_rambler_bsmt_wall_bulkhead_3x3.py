"""C12 3000x250x3000 mm poured `concrete` (#808280) cellar bulkhead wall seated at z=0 with separate left/right piers and lintel framing a clear 1100x1950 mm cellar entry opening, heavy `steel` (#4e545c) jamb frame, and a real inward-swinging flush `painted_metal` (#5b636b) steel security door with `brass` (#c9a24b) deadbolt plate hinged via `s3d.joint('cellar_inner_door_hinge', door_leaf, kind='revolute', axis='Z', range=(0, 100))`.

No cuts or material nodes; the wall is one joined `concrete` solid at z=0.
"""
import sand3d as s3d

W, T, H = 3000, 250, 3000
OPEN_W, OPEN_H = 1100, 1950

CONCRETE = ("concrete", "#808280")
STEEL = ("steel", "#4e545c")
DOOR = ("painted_metal", "#5b636b")
BRASS = ("brass", "#c9a24b")


def build():
    wall = s3d.material(s3d.box("cellar_bulkhead_wall", W, T, H), *CONCRETE)

    # Clear 1100x1950 mm cellar entry opening framed by left/right piers and a lintel
    pier_w = (W - OPEN_W) // 2
    pier_l = H - OPEN_H
    pier_x = -(W / 2 - pier_w / 2)
    pier = s3d.material(s3d.at(s3d.box("cellar_bulkhead_pier", pier_w, T, pier_l),
                               x=pier_x, z=0), *CONCRETE)
    twin = s3d.material(s3d.at(s3d.box("cellar_bulkhead_pier", pier_w, T, pier_l),
                                x=-pier_x, z=0), *CONCRETE)
    lintel = s3d.material(s3d.at(s3d.box("cellar_bulkhead_lintel", OPEN_W, T, pier_l),
                                 z=H - pier_l), *CONCRETE)

    # Heavy 120x120 mm steel jamb frame and inner door leaf
    jamb_w = 120
    jamb_l = 120
    jamb = s3d.material(s3d.at(s3d.box("cellar_bulkhead_left_jamb", jamb_w, T, jamb_l),
                               x=-640, z=OPEN_H), *STEEL)
    jamb_r = s3d.material(s3d.at(s3d.box("cellar_bulkhead_right_jamb", jamb_w, T, jamb_l),
                                 x=640, z=OPEN_H), *STEEL)
    door_leaf = s3d.material(s3d.at(s3d.box("cellar_bulkhead_door_leaf", OPEN_W - 240, 210, 1750),
                                    z=OPEN_H + 20), *DOOR)
    plate_w = 100
    plate = s3d.material(s3d.at(s3d.box("cellar_inner_door_hinge", plate_w, 20, 160),
                                 x=-450, z=OPEN_H + 1590), *BRASS)

    wall = s3d.join(wall, pier, twin, lintel, jamb, jamb_r, door_leaf, plate)
    s3d.joint("cellar_inner_door_hinge", door_leaf, on=s3d.bbox(wall, "-X-Y-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    return s3d.assembly("c12_rambler_bsmt_wall_bulkhead_3x3", wall)
