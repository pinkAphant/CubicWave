"""Illuminated magnifier research desk with twin articulated lenses 1380x740x1340 mm."""
import sand3d as s3d

TOP = ("walnut", "#6E4E34")
FRAME = ("steel", "#383D43")
GLASS = ("glass", "#D8EEF4")
LAMP = ("light", "#FFF0B0")
BP = ("painted_metal", "#25548F")


def build():
    parts = []
    for sx in (-625, 625):
        for sy in (-305, 305):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_b", 1240, 44, 44), *FRAME), y=305, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1380, 740, 48), *TOP), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_bank", 420, 620, 460), *TOP), x=430, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_1", 120, 24, 24), *FRAME), x=430, y=-318, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_2", 120, 24, 24), *FRAME), x=430, y=-318, z=500))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 740, 520, 10), *BP), x=-120, y=-20, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_stem", 30, 30, 380), *FRAME), x=-550, y=250, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 30, 220, 26), *FRAME), x=-550, y=150, z=1228))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_head", 140, 140, 56), *LAMP), x=-550, y=60, z=1188))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lens_stand", 34, 320), *FRAME), x=280, y=120, z=868))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_lens", 180, 24), *GLASS), x=200, y=20, z=1158))
    return s3d.assembly("research_magnifier_desk", *parts)
