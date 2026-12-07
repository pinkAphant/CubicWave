"""Twig-framed starter tool cupboard with open plank shelves 780x520x1520 mm."""
import sand3d as s3d

WOOD = ("pine", "#B88C5A")
BARK = ("bark", "#6E5238")
IRON = ("steel", "#484B4F")
PAPER = ("fabric", "#E6DFC8")


def build():
    parts = []
    # Four corner timber/steel legs
    for sx in (-345, 345):
        for sy in (-215, 215):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 70, 70, 90), *WOOD), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 780, 520, 36), *WOOD), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 780, 36, 1390), *WOOD), y=242, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_l", 36, 520, 1390), *WOOD), x=-372, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_r", 36, 520, 1390), *WOOD), x=372, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 800, 540, 40), *WOOD), z=1480))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 708, 460, 28), *WOOD), y=10, z=576))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 708, 460, 28), *WOOD), y=10, z=1035))
    with s3d.facets(10):
        for i, bx in enumerate((-195, -130, -65), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bp_roll_{i}", 48, 380), *PAPER), x=bx, y=-170, z=1087, rx=-90))
    parts.append(s3d.at(s3d.material(s3d.box("door_main", 696, 32, 903), *WOOD), y=-244, z=126))
    parts.append(s3d.at(s3d.material(s3d.box("door_brace_top", 656, 22, 55), *IRON), y=-266, z=919))
    parts.append(s3d.at(s3d.material(s3d.box("door_brace_bot", 656, 22, 55), *IRON), y=-266, z=186))
    return s3d.assembly("tc_twig_frame", *parts)
