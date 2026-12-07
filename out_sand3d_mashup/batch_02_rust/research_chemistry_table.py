"""Salvage chemistry research table with glass beaker rack and burner 1460x760x1260 mm."""
import sand3d as s3d

TOP = ("painted_metal", "#454E54")
FRAME = ("steel", "#34393E")
GLASS = ("glass", "#C8EAEF")
LIQUID = ("light", "#44E892")
BP = ("painted_metal", "#2B5B9E")


def build():
    parts = []
    for sx in (-665, 665):
        for sy in (-315, 315):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_b", 1320, 44, 44), *FRAME), y=315, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1460, 760, 48), *TOP), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_bank", 420, 640, 460), *TOP), x=470, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_1", 120, 24, 24), *FRAME), x=470, y=-328, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull_2", 120, 24, 24), *FRAME), x=470, y=-328, z=500))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 740, 520, 10), *BP), x=-120, y=-20, z=868))
    with s3d.facets(10):
        for i, bx in enumerate((180, 310, 440), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"beaker_{i}", 90, 200), *GLASS), x=bx, y=140, z=868))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fluid_{i}", 74, 110), *LIQUID), x=bx, y=140, z=878))
    return s3d.assembly("research_chemistry_table", *parts)
