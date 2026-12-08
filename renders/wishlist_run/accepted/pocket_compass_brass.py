"""Machined brass pocket lensatic compass with hinged cover (54x54x18 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D6AF4A")
DIAL = ("ceramic", "#F2ECE0")
RED = ("painted_metal", "#C82824")
GLASS = ("glass", "#DCEEF2")


def build():
    with s3d.facets(20):
        base = s3d.cylinder("compass_base", 54, 10)
        dial = s3d.at(s3d.material(s3d.cylinder("rose_dial", 44, 4), *DIAL), z=10)
        needle = s3d.at(s3d.material(s3d.box("north_needle", 4, 34, 4), *RED), z=14)
        lid = s3d.at(s3d.material(s3d.cylinder("compass_lid", 54, 4), *BRASS), z=14)
        lens = s3d.at(s3d.material(s3d.cylinder("lens_pane", 44, 4), *GLASS), z=14)
    lid_group = s3d.group("compass_lid_group", lid, lens)
    s3d.joint("compass_lid_hinge", lid_group, on=s3d.bbox(base, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 100))
    return s3d.assembly("pocket_compass_brass",
                        s3d.material(base, *BRASS), dial, needle, lid_group)
