"""Engraved brushed-silver hinged cigarette case with brass clasp (96x78x20 mm)."""
import sand3d as s3d

SILVER = ("brushed_steel", "#D4DAE0")
BRASS = ("brass", "#E0B43E")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("case_bottom", 94, 76, 10), *SILVER), 2),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("case_top", 94, 76, 10), *SILVER), 2), z=10),
        s3d.at(s3d.material(s3d.box("case_clasp", 16, 6, 8), *BRASS), y=-38, z=8),
        s3d.at(s3d.material(s3d.box("case_hinge", 52, 6, 6), *BRASS), y=38, z=8),
    ]
    return s3d.assembly("smoke_cigarette_case_metal", *parts)
