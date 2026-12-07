"""Salvage drafting & caliper table with angled drawing board and side tray 1480x800x1180 mm."""
import sand3d as s3d

WOOD = ("birch", "#C09C6E")
FRAME = ("steel", "#454B52")
BP = ("painted_metal", "#2D64A8")
IRON = ("brushed_steel", "#707880")


def build():
    parts = []
    for sx in (-675, 675):
        for sy in (-335, 335):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_b", 1340, 44, 44), *FRAME), y=335, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1480, 800, 48), *WOOD), z=820))
    parts.append(s3d.at(s3d.material(s3d.wedge("drafting_wedge", 1200, 640, 110), *WOOD), x=-60, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 680, 480, 12), *BP), x=-60, y=-20, z=933, rx=9))
    return s3d.assembly("research_caliper_table", *parts)
