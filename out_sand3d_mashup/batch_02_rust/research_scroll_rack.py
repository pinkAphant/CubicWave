"""Blueprint archive research table with vertical scroll dispenser 1520x780x1520 mm."""
import sand3d as s3d

WOOD = ("oak", "#946A42")
FRAME = ("steel", "#3E4348")
BP = ("painted_metal", "#2C60A4")
PAPER = ("fabric", "#ECE4CE")
LAMP = ("light", "#FFE082")


def build():
    parts = []
    for sx in (-695, 695):
        for sy in (-325, 325):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_b", 1380, 44, 44), *FRAME), y=325, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1520, 780, 48), *WOOD), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_bank", 420, 660, 460), *WOOD), x=500, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_1", 120, 24, 24), *FRAME), x=500, y=-338, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_2", 120, 24, 24), *FRAME), x=500, y=-338, z=500))
    parts.append(s3d.at(s3d.material(s3d.wedge("drafting_wedge", 1240, 620, 110), *WOOD), x=-60, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 680, 480, 12), *BP), x=-60, y=-20, z=933, rx=9))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_stem", 30, 30, 380), *FRAME), x=-620, y=270, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 30, 220, 26), *FRAME), x=-620, y=170, z=1228))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_head", 140, 140, 56), *LAMP), x=-620, y=80, z=1188))
    parts.append(s3d.at(s3d.material(s3d.box("back_hutch", 1420, 180, 440), *WOOD), y=290, z=868))
    with s3d.facets(10):
        for i, rx in enumerate((-360, -280, -200), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"scroll_{i}", 54, 420), *PAPER), x=rx, y=250, z=908))
    return s3d.assembly("research_scroll_rack", *parts)
