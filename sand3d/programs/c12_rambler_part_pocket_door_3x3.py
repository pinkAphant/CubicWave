"""Double-skin pocket partition with a real sliding birch leaf."""
import sand3d as s3d
from c12_rambler_common import box

WALL = ("ceramic", "#f0ede5")
BIRCH = ("birch", "#efeae0")
ALUMINIUM = ("aluminium", "#aeb5bc")
BRASS = ("brass", "#d8a84e")
PIECE_META = {"mass_kg": {"pocket_door_slide": 28.0}}


def build():
    parts = [box("left_wing", 570, 160, 3000, WALL, x=-1215),
             box("pocket_front_skin", 1570, 50, 3000, WALL, x=715, y=-55),
             box("pocket_back_skin", 1570, 50, 3000, WALL, x=715, y=55)]
    header = box("opening_header", 860, 160, 920, WALL, x=-500, z=2080)
    parts.extend((header, box("track_header", 1700, 50, 60, ALUMINIUM, x=350, z=2020),
                  box("left_casing", 70, 20, 2080, BIRCH, x=-895, y=-66),
                  box("right_casing", 70, 20, 2080, BIRCH, x=-105, y=-66),
                  box("head_casing", 860, 20, 70, BIRCH, x=-500, y=-66, z=2080)))
    slab = box("pocket_leaf", 840, 38, 2060, BIRCH, x=-500, z=10)
    pull = box("recessed_edge_pull", 30, 20, 160, BRASS, x=-90, y=-30, z=1000)
    leaf = s3d.group("pocket_door", slab, pull)
    s3d.joint("pocket_door_slide", leaf, on=s3d.bbox(header, "-Z"), kind="prismatic", axis="X", range=(0, 840))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_part_pocket_door_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_part_pocket_door_3x3.glb")
