"""Shenmue PS2-style machiya_charcoal townhouse facade seated at z=0."""
import sand3d as s3d

W, D, H = 2400, 900, 2600
WOOD = ("walnut", "#262528")
PAPER = ("light", "#f2ead8")
TILE = ("ceramic", "#23262C")
FRAME = ("oak", "#5A3B22")


def build():
    parts = []
    # Two-story narrow townhouse front with real recessed doorway
    parts.append(s3d.at(s3d.material(s3d.box("left_pier", 700, 240, H), *WOOD), x=-850, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("right_pier", 700, 240, H), *WOOD), x=850, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lintel_wall", 1000, 240, 400), *WOOD), x=0, y=0, z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("mid_band", 2400, 280, 120), *WOOD), x=0, y=-20, z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("shoji_upper", 1400, 60, 900), *PAPER), x=0, y=-40, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("muntin_v", 40, 80, 900), *FRAME), x=0, y=-60, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("muntin_h", 1400, 80, 40), *FRAME), x=0, y=-60, z=1730))
    parts.append(s3d.at(s3d.material(s3d.box("door_frame", 1000, 280, 2200), *FRAME), x=0, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("door_leaf", 840, 40, 2040), *WOOD), x=0, y=-120, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("eave_slab", 2600, 900, 100), *TILE), x=0, y=-200, z=2500))
    parts.append(s3d.at(s3d.material(s3d.wedge("eave_slope", 2600, 900, 100), *TILE), x=0, y=-200, z=2500))
    return s3d.assembly("shenmue_machiya_townhouse_facade", *parts)
