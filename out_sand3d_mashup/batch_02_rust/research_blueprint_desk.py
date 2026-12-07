"""Classic Rust research table with blueprint sheets, calipers, and gooseneck lamp 1420x760x1280 mm."""
import sand3d as s3d

WOOD = ("oak", "#966E46")
FRAME = ("steel", "#3D4248")
BP = ("painted_metal", "#2A589C")
LAMP = ("light", "#FFE48A")
BRASS = ("brass", "#C29942")


def build():
    parts = []
    for sx in (-645, 645):
        for sy in (-315, 315):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_b", 1280, 44, 44), *FRAME), y=315, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1420, 760, 48), *WOOD), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_bank", 420, 640, 460), *WOOD), x=450, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_1", 120, 24, 24), *FRAME), x=450, y=-328, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_2", 120, 24, 24), *FRAME), x=450, y=-328, z=500))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 740, 520, 10), *BP), x=-120, y=-20, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_stem", 30, 30, 380), *FRAME), x=-570, y=260, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 30, 220, 26), *FRAME), x=-570, y=160, z=1228))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_head", 140, 140, 56), *LAMP), x=-570, y=70, z=1188))
    return s3d.assembly("research_blueprint_desk", *parts)
