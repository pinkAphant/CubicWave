"""Bunker steel laboratory research desk with shielded cabinet drawers 1540x800x1320 mm."""
import sand3d as s3d

TOP = ("brushed_steel", "#687078")
FRAME = ("steel", "#383D42")
BP = ("painted_metal", "#285898")
LAMP = ("light", "#E8F4FF")


def build():
    parts = []
    for sx in (-705, 705):
        for sy in (-335, 335):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_b", 1400, 44, 44), *FRAME), y=335, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1540, 800, 48), *TOP), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_bank", 420, 680, 460), *TOP), x=510, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_1", 120, 24, 24), *FRAME), x=510, y=-348, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_2", 120, 24, 24), *FRAME), x=510, y=-348, z=500))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 740, 520, 10), *BP), x=-120, y=-20, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_stem", 30, 30, 380), *FRAME), x=-630, y=280, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 30, 220, 26), *FRAME), x=-630, y=180, z=1228))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_head", 140, 140, 56), *LAMP), x=-630, y=90, z=1188))
    return s3d.assembly("research_armored_lab", *parts)
