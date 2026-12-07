"""Sloped twin-leaf steel cellar bulkhead with an open walk-down throat."""
import sand3d as s3d
from c12_rambler_common import box, profile

CONCRETE = ("concrete", "#8e8e88")
STEEL = ("painted_metal", "#465258")
HANDLE = ("steel", "#aeb5bc")
PIECE_META = {"colliderMode": "trimesh", "mass_kg": {"bulkhead_leaf_l_hinge": 32.0, "bulkhead_leaf_r_hinge": 32.0}}


def leaf(name, x):
    ob = profile(name, [(-1090, 350), (1090, 1300), (1090, 1250), (-1090, 300)], 750, STEEL, x=x)
    grip = box(f"{name}_lift_handle", 180, 40, 40, HANDLE, x=x, y=-650, z=690)
    return s3d.group(name, ob, grip)


def build():
    parts = [box("back_curb", 1700, 100, 1300, CONCRETE, y=1050)]
    cheeks = []
    for sign, tag in ((-1, "l"), (1, "r")):
        cheek = profile(f"side_cheek_{tag}", [(-1100, 0), (1100, 0), (1100, 1300), (-1100, 350)], 80, STEEL, x=sign * 810)
        curb = box(f"side_curb_{tag}", 100, 2200, 150, CONCRETE, x=sign * 750)
        parts.extend((cheek, curb))
        cheeks.append(cheek)
    left = leaf("bulkhead_leaf_l", -385)
    right = leaf("bulkhead_leaf_r", 385)
    s3d.joint("bulkhead_leaf_l_hinge", left, on=s3d.bbox(cheeks[0], "+X"), kind="revolute", axis="Y", range=(-105, 0))
    s3d.joint("bulkhead_leaf_r_hinge", right, on=s3d.bbox(cheeks[1], "-X"), kind="revolute", axis="Y", range=(0, 105))
    return s3d.assembly("c12_rambler_bsmt_bulkhead_hood_3x3", *parts, left, right)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_bsmt_bulkhead_hood_3x3.glb")
