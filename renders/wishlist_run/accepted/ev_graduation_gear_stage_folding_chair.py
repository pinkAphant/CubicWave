"""Stylized low-poly graduation gear (stage folding chair) seated at z=0."""
import sand3d as s3d

VELVET = ("velvet", "#203868")
CHROME = ("chrome", "#D4DCE2")
RUBBER = ("rubber", "#22252A")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-230, 230):
            for sy in (-220, 220):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}_{sy}", 28, 420), *CHROME), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("seat_cushion", 520, 480, 70), *VELVET), z=420))
        parts.append(s3d.at(s3d.material(s3d.box("backrest", 500, 60, 350), *VELVET), y=220, z=490))
        parts.append(s3d.at(s3d.material(s3d.box("gang_bracket", 520, 30, 30), *BRASS), y=220, z=460))
    return s3d.assembly("ev_graduation_gear_stage_folding_chair", *parts)
