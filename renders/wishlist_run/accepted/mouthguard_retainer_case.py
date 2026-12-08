"""Vented hinged retainer clamshell case with star-cut air slots."""
import sand3d as s3d

WIDTH = 82
DEPTH = 76
HEIGHT = 30
TEAL = ("plastic", "#42C4B8")
WHITE = ("plastic", "#F4F6F8")


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.box("retainer_case_base", WIDTH, DEPTH, 16), *TEAL), z=0)
        base = s3d.shell(base, 3, open="+Z")
        lid = s3d.at(s3d.material(s3d.box("retainer_case_lid", WIDTH, DEPTH, 14), *TEAL), z=16)
        lid = s3d.shell(lid, 3, open="-Z")
        lid = s3d.cut(lid, *[s3d.at(s3d.box(f"star_slot_{i}", 10, 24, 10), x=-24 + i * 16, z=22) for i in range(4)])
        tray = s3d.at(s3d.material(s3d.box("retainer_inner_tray", 70, 62, 10), *WHITE), z=3)
        guard = s3d.at(s3d.material(s3d.box("retainer_arch", 62, 42, 12), *WHITE), z=13)
        guard = s3d.shell(guard, 3, open="-Z")
    hinge = s3d.joint("retainer_case_hinge", lid, on=s3d.bbox(base, "+Y+Z"), axis="X", range=(0, 105))
    return s3d.assembly("mouthguard_retainer_case", base, hinge, tray, guard)
