"""Reinforced salvage doorway with hinged car-hood door leaf."""
import sand3d as s3d

STEEL = ("steel", "#584032")
HOOD = ("painted_metal", "#385a6e")
LEAF = ("steel", "#6d4128")
BAR = ("steel", "#23262A")

WIDTH = 1400
DEPTH = 380
HEIGHT = 2250


def build():
    parts = []
    # Welded angle-iron frame (1400 x 380 x 2250)
    for side, sx in [("left", -1), ("right", 1)]:
        post = s3d.at(s3d.material(s3d.box(f"frame_post_{side}", 120, DEPTH, HEIGHT), *STEEL), x=sx * 640, z=0)
        parts.append(post)
    lintel = s3d.at(s3d.material(s3d.box("frame_lintel", 1160, DEPTH, 140), *STEEL), z=2110)
    threshold = s3d.at(s3d.material(s3d.box("frame_threshold", 1160, DEPTH, 40), *STEEL), z=0)
    parts.extend([lintel, threshold])

    # Patchwork car-hood panels on frame posts
    for side, sx in [("left", -1), ("right", 1)]:
        for pz in [320, 920, 1520]:
            patch = s3d.at(s3d.material(s3d.box(f"hood_patch_{side}_{pz}", 140, 24, 280), *HOOD), x=sx * 640, y=-190, z=pz)
            parts.append(patch)

    # Hinged heavy steel door leaf (1140 x 60 x 2060)
    leaf_panel = s3d.at(s3d.material(s3d.box("salvage_door_leaf", 1140, 60, 2060), *LEAF), x=0, y=0, z=40)
    leaf_hood = s3d.at(s3d.material(s3d.box("door_hood_panel", 1020, 20, 1820), *HOOD), x=0, y=-40, z=140)
    peep_frame = s3d.at(s3d.material(s3d.box("peep_hood", 220, 24, 140), *BAR), x=0, y=-56, z=1480)
    leaf_grp = s3d.group("salvage_door_group", leaf_panel, leaf_hood, peep_frame)
    s3d.joint("salvage_door_hinge", leaf_grp, on=s3d.bbox(parts[0], "+X-Z"), kind="revolute", axis="Z", range=(0, 105))
    parts.append(leaf_grp)

    return s3d.assembly("scrap_fort_salvage_doorframe", *parts)
