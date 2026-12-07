"""Ribbed clamshell sunglasses hard case with chrome hinge accent (165x68x42 mm)."""
import sand3d as s3d

CASE = ("leather", "#242830")
HINGE = ("chrome", "#D4DAE0")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("case_lower", 164, 66, 22), *CASE), 6),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("case_upper", 164, 66, 22), *CASE), 6), z=20),
        s3d.at(s3d.material(s3d.box("hinge_bar", 110, 8, 8), *HINGE), y=32, z=18),
    ]
    return s3d.assembly("nightstand_sunglasses_case_hard", *parts)
