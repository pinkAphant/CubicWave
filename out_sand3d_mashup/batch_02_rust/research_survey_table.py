"""Collapsible wooden survey table with compass box and rolled charts 1280x700x1020 mm."""
import sand3d as s3d

WOOD = ("pine", "#B48C5A")
FRAME = ("birch", "#9C784E")
BP = ("painted_metal", "#3064A6")
BRASS = ("brass", "#C49C42")


def build():
    parts = []
    for sx in (-575, 575):
        for sy in (-285, 285):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_b", 1140, 44, 44), *FRAME), y=285, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1280, 700, 48), *WOOD), z=820))
    parts.append(s3d.at(s3d.material(s3d.wedge("drafting_wedge", 1000, 540, 110), *WOOD), x=-60, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 680, 480, 12), *BP), x=-60, y=-20, z=933, rx=9))
    return s3d.assembly("research_survey_table", *parts)
