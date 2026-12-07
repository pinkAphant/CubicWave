"""Articulated timber inner door for the 9 m igloo; a real 1800 x 2200 opening."""
import sand3d as s3d

CLEAR_WIDTH_MM = 1800
CLEAR_HEIGHT_MM = 2200
LEAF_WIDTH_MM = 1740
LEAF_HEIGHT_MM = 2140
HINGE_RANGE = (0, 95)
WOOD = ("walnut", "#725039")
OAK = ("oak", "#A47B50")
IRON = ("steel", "#363D42")


def build():
    left = s3d.at(s3d.box("inner_door_jamb_left", 100, 200, 2300), x=-950)
    right = s3d.at(s3d.box("inner_door_jamb_right", 100, 200, 2300), x=950)
    head = s3d.at(s3d.box("inner_door_lintel", 2000, 200, 100), z=2200)
    for part in (left, right, head):
        s3d.material(part, *OAK)

    leaf = None
    for index in range(6):
        plank = s3d.at(s3d.box("inner_door_plank", 290, 60, LEAF_HEIGHT_MM),
                       x=-LEAF_WIDTH_MM / 2 + 145 + index * 290)
        leaf = plank if leaf is None else s3d.join(leaf, plank)
    for z in (350, 1650):
        leaf = s3d.join(leaf, s3d.at(s3d.box("inner_door_ledge", 1640, 82, 90), y=18, z=z))
    handle = s3d.at(s3d.box("inner_door_handle", 45, 95, 160), x=690, y=55, z=1030)
    leaf = s3d.join(leaf, handle)
    s3d.material(leaf, *WOOD)
    s3d.at(leaf, z=0)
    s3d.joint("inner_door_hinge", leaf, on=s3d.bbox(left, "+X-Z"),
              axis="Z", range=HINGE_RANGE)
    return s3d.assembly("c12_igloo_door", left, right, head, leaf)


PIECE_META = {"roles": {"inner_door_leaf": "door", "inner_door_hinge": "door"}}


if __name__ == "__main__":
    s3d.export(build(), "delivery/igloo/c12_igloo_door.glb")
