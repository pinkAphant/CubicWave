"""Compact keylock cabin tool cupboard with pitched shingle top 800x540x1620 mm."""
import sand3d as s3d

WOOD = ("walnut", "#6B4C34")
TRIM = ("oak", "#8C6342")
IRON = ("steel", "#3A3D40")
LOCK = ("brass", "#C99E44")
PAPER = ("fabric", "#DDD4BC")


def build():
    parts = []
    # Four corner timber/steel legs
    for sx in (-355, 355):
        for sy in (-225, 225):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 70, 70, 90), *WOOD), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 800, 540, 36), *WOOD), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 800, 36, 1390), *WOOD), y=252, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_l", 36, 540, 1390), *WOOD), x=-382, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_r", 36, 540, 1390), *WOOD), x=382, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 820, 560, 40), *WOOD), z=1480))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 728, 480, 28), *WOOD), y=10, z=576))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 728, 480, 28), *WOOD), y=10, z=1035))
    with s3d.facets(10):
        for i, bx in enumerate((-200, -135, -70), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bp_roll_{i}", 48, 400), *PAPER), x=bx, y=-180, z=1087, rx=-90))
    parts.append(s3d.at(s3d.material(s3d.box("door_main", 716, 32, 1306), *WOOD), y=-254, z=126))
    parts.append(s3d.at(s3d.material(s3d.box("door_brace_top", 676, 22, 55), *IRON), y=-276, z=1322))
    parts.append(s3d.at(s3d.material(s3d.box("door_brace_bot", 676, 22, 55), *IRON), y=-276, z=186))
    parts.append(s3d.at(s3d.material(s3d.box("keylock_body", 86, 40, 110), *LOCK), x=200, y=-290, z=734))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("key_cylinder", 32, 26), *IRON), x=200, y=-306, z=779, rx=-90))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_l", 430, 590, 100), *IRON), x=-200, z=1520, rz=90))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_r", 430, 590, 100), *IRON), x=200, z=1520, rz=-90))
    parts.append(s3d.at(s3d.material(s3d.box("side_rack_bar", 28, 420, 32), *IRON), x=418, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("side_tool_axe", 20, 42, 420), *WOOD), x=430, y=-60, z=960))
    return s3d.assembly("tc_keylock_cabinet", *parts)
