"""Reach-in closet front with twin operable louvered leaves."""
import sand3d as s3d
from c12_rambler_common import wall_frame, louvered_leaf

DRYWALL = ("ceramic", "#f0ede5")
PINE = ("pine", "#d9c4a0")
BIRCH = ("birch", "#f4f0e8")
PIECE_META = {"mass_kg": {"closet_door_l_hinge": 22.0, "closet_door_r_hinge": 22.0}}


def build():
    parts = wall_frame("closet", 3000, 160, 3000, 1500, 2080, DRYWALL, BIRCH)
    left = louvered_leaf("closet_leaf_l", 740, 2070, PINE, x=-380, z=10)
    right = louvered_leaf("closet_leaf_r", 740, 2070, PINE, x=380, z=10)
    s3d.joint("closet_door_l_hinge", left, on=s3d.bbox(parts[0], "+X-Z"), axis="Z", range=(-105, 0))
    s3d.joint("closet_door_r_hinge", right, on=s3d.bbox(parts[2], "-X-Z"), axis="Z", range=(0, 105))
    return s3d.assembly("c12_rambler_part_closet_double_3x3", *parts, left, right)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_part_closet_double_3x3.glb")
