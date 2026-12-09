"""Open walnut-door bristle dartboard cabinet with brass darts (1020x140x620mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
CHALK = ("painted_metal", "#22262C")
SISAL_BLK = ("fabric", "#1E2024")
SISAL_RED = ("fabric", "#D42626")
SISAL_GRN = ("fabric", "#24A848")
SISAL_WHT = ("fabric", "#F4F4F0")
CHROME = ("chrome", "#D8DEE6")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Open walnut cabinet box (1020x140x620)
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 1020, 24, 620), *WALNUT), y=58, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 1020, 116, 24), *WALNUT), y=-12, z=596))
    parts.append(s3d.at(s3d.material(s3d.box("cab_bot", 1020, 116, 24), *WALNUT), y=-12, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_l", 24, 116, 572), *WALNUT), x=-498, y=-12, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("cab_r", 24, 116, 572), *WALNUT), x=498, y=-12, z=24))
    # Open chalkboard doors swung outward
    parts.append(s3d.at(s3d.material(s3d.box("door_l", 240, 18, 560), *CHALK), x=-620, y=-40, z=30, rz=-35))
    parts.append(s3d.at(s3d.material(s3d.box("door_r", 240, 18, 560), *CHALK), x=620, y=-40, z=30, rz=35))
    # Sisal dartboard (d=456, 8 alternating sectors)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("board_blk", 456, 36), *SISAL_BLK), y=-24, z=310, rx=90))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_red", 220, 12), *SISAL_RED), y=-58, z=310, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_grn", 110, 12), *SISAL_GRN), y=-68, z=310, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_wht", 44, 12), *SISAL_WHT), y=-78, z=310, rx=90))
    # 3 brass-tip darts stuck in the board
    for i, (dx, dz) in enumerate(((-40, 340), (30, 280), (10, 380))):
        parts.append(s3d.at(s3d.material(s3d.cylinder(f"dart_{i}", 10, 60), *BRASS), x=dx, y=-60, z=dz, rx=90))
    return s3d.assembly("hobby_dartboard_cabinet_wood_open", *parts)
