"""Double six-lite French patio doors in a sage rambler wall."""
import sand3d as s3d
from c12_rambler_common import box, wall_frame, framed_leaf

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f4f2ec")
GLASS = ("glass", "#a4d5f0")
ALUMINIUM = ("aluminium", "#aeb5bc")
BRASS = ("brass", "#d8a84e")
PIECE_META = {"mass_kg": {"french_patio_l_hinge": 36.0, "french_patio_r_hinge": 36.0}}


def build():
    parts = wall_frame("french_patio", 3000, 240, 3000, 1600, 2100, PINE, BIRCH)
    parts.append(box("aluminium_sill", 1600, 120, 30, ALUMINIUM))
    leaves = []
    for sign, tag in ((-1, "l"), (1, "r")):
        leaf = framed_leaf(f"french_leaf_{tag}", 780, 2060, BIRCH, GLASS, x=sign * 400, z=30, lites=3)
        pull = box(f"french_pull_{tag}", 35, 40, 180, BRASS, x=sign * 70, y=-55, z=1000)
        leaves.append(s3d.group(f"french_door_{tag}", leaf, pull))
    s3d.joint("french_patio_l_hinge", leaves[0], on=s3d.bbox(parts[0], "+X-Z"), axis="Z", range=(-105, 0))
    s3d.joint("french_patio_r_hinge", leaves[1], on=s3d.bbox(parts[2], "-X-Z"), axis="Z", range=(0, 105))
    return s3d.assembly("c12_rambler_wall_french_patio_3x3", *parts, *leaves)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_french_patio_3x3.glb")
