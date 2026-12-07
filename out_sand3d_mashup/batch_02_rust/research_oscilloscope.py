"""Electronics research desk with CRT oscilloscope unit and soldering station 1500x780x1380 mm."""
import sand3d as s3d

TOP = ("oak", "#8E6640")
FRAME = ("steel", "#3B4046")
CASE = ("painted_metal", "#5C6860")
SCREEN = ("light", "#48F078")
LAMP = ("light", "#FFE48A")
BP = ("painted_metal", "#265594")


def build():
    parts = []
    for sx in (-685, 685):
        for sy in (-325, 325):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_b", 1360, 44, 44), *FRAME), y=325, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1500, 780, 48), *TOP), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_bank", 420, 660, 460), *TOP), x=490, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_1", 120, 24, 24), *FRAME), x=490, y=-338, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_2", 120, 24, 24), *FRAME), x=490, y=-338, z=500))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 740, 520, 10), *BP), x=-120, y=-20, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_stem", 30, 30, 380), *FRAME), x=-610, y=270, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 30, 220, 26), *FRAME), x=-610, y=170, z=1228))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_head", 140, 140, 56), *LAMP), x=-610, y=80, z=1188))
    parts.append(s3d.at(s3d.material(s3d.box("osc_case", 340, 320, 260), *CASE), x=490, y=120, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("osc_crt", 220, 20, 180), *SCREEN), x=490, y=-42, z=908))
    return s3d.assembly("research_oscilloscope", *parts)
