"""Chief engineer research desk with overhead drafting bar and parts bins 1620x820x1560 mm."""
import sand3d as s3d

TOP = ("walnut", "#6C4C34")
FRAME = ("steel", "#383D43")
BP = ("painted_metal", "#2A5A9E")
LAMP = ("light", "#FFE694")
BIN = ("painted_metal", "#9C3B2E")


def build():
    parts = []
    for sx in (-745, 745):
        for sy in (-345, 345):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_b", 1480, 44, 44), *FRAME), y=345, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1620, 820, 48), *TOP), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_bank", 420, 700, 460), *TOP), x=550, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_1", 120, 24, 24), *FRAME), x=550, y=-358, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_2", 120, 24, 24), *FRAME), x=550, y=-358, z=500))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 740, 520, 10), *BP), x=-120, y=-20, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_stem", 30, 30, 380), *FRAME), x=-670, y=290, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 30, 220, 26), *FRAME), x=-670, y=190, z=1228))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_head", 140, 140, 56), *LAMP), x=-670, y=100, z=1188))
    parts.append(s3d.at(s3d.material(s3d.box("back_hutch", 1520, 180, 440), *TOP), y=310, z=868))
    for bx in (-360, 0, 360):
        parts.append(s3d.at(s3d.material(s3d.box(f"parts_bin_{bx}", 260, 160, 120), *BIN), x=bx, y=270, z=1308))
    return s3d.assembly("research_engineer_lamp", *parts)
