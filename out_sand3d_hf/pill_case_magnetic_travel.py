"""Hinged aluminium pocket case with removable four-quadrant tray."""
import sand3d as s3d

METAL = ("aluminium", "#4A525E")
TRAY = ("plastic", "#ECEFF2")
WIDTH = 92
DEPTH = 68
HEIGHT = 22


def build():
    base = s3d.box("case_base", 92, 68, 14)
    cavity = s3d.at(s3d.box("case_cavity_tool", 76, 52, 11), z=3)
    base = s3d.at(s3d.material(s3d.cut(base, cavity), *METAL), z=0)
    lid = s3d.at(s3d.material(s3d.chamfer(s3d.box("case_lid", 92, 68, 8), 2), *METAL), z=14)
    quadrants = []
    for name, x, y in (("front_left", -19, -13), ("front_right", 19, -13), ("back_left", -19, 13), ("back_right", 19, 13)):
        pod = s3d.at(s3d.material(s3d.box(f"removable_quadrant_{name}", 34, 22, 10), *TRAY), x=x, y=y, z=3)
        quadrants.append(pod)
    clasp = s3d.at(s3d.material(s3d.box("magnetic_clasp", 20, 10, 8), *METAL), y=-29, z=8)
    moving_lid = s3d.group("hinged_case_lid", lid)
    s3d.joint("pill_case_hinge", moving_lid, on=s3d.bbox(base, "+Y+Z"), kind="revolute", axis="X", range=(0, 110))
    return s3d.assembly("pill_case_magnetic_travel", base, *quadrants, clasp, moving_lid)
