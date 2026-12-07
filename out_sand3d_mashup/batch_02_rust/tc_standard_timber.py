"""Standard timber tool cupboard with lower locker and upper blueprint bay 860x560x1660 mm."""
import sand3d as s3d

WOOD = ("oak", "#9C7146")
TRIM = ("pine", "#B98F5D")
IRON = ("steel", "#3D4147")
PAPER = ("fabric", "#E4DCC4")
LOCK = ("brass", "#B58D3D")


def build():
    parts = []
    # Four corner timber/steel legs
    for sx in (-385, 385):
        for sy in (-235, 235):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 70, 70, 90), *WOOD), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 860, 560, 36), *WOOD), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 860, 36, 1530), *WOOD), y=262, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_l", 36, 560, 1530), *WOOD), x=-412, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_r", 36, 560, 1530), *WOOD), x=412, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 880, 580, 40), *WOOD), z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 788, 500, 28), *WOOD), y=10, z=625))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 788, 500, 28), *WOOD), y=10, z=1130))
    with s3d.facets(10):
        for i, bx in enumerate((-215, -150, -85), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bp_roll_{i}", 48, 420), *PAPER), x=bx, y=-190, z=1182, rx=-90))
    parts.append(s3d.at(s3d.material(s3d.box("door_main", 776, 32, 1438), *WOOD), y=-264, z=126))
    parts.append(s3d.at(s3d.material(s3d.box("door_brace_top", 736, 22, 55), *IRON), y=-286, z=1454))
    parts.append(s3d.at(s3d.material(s3d.box("door_brace_bot", 736, 22, 55), *IRON), y=-286, z=186))
    parts.append(s3d.at(s3d.material(s3d.box("keylock_body", 86, 40, 110), *LOCK), x=215, y=-300, z=800))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("key_cylinder", 32, 26), *IRON), x=215, y=-316, z=845, rx=-90))
    parts.append(s3d.at(s3d.material(s3d.box("side_rack_bar", 28, 440, 32), *IRON), x=448, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("side_tool_axe", 20, 42, 420), *WOOD), x=460, y=-60, z=1100))
    return s3d.assembly("tc_standard_timber", *parts)
