"""Vertical metal-cutting bandsaw crafting table with twin wheel housings 1120x840x1840 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#9C3C2C")
STEEL = ("steel", "#383D42")
TABLE = ("brushed_steel", "#7A828A")
BLADE = ("chrome", "#C4CCD4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("saw_base", 960, 760, 780), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("saw_table", 820, 720, 54), *TABLE), x=-120, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("spine_col", 260, 340, 1020), *BODY), x=320, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("upper_wheel_box", 760, 360, 420), *BODY), x=60, z=1420))
    parts.append(s3d.at(s3d.material(s3d.box("saw_blade", 14, 34, 580), *BLADE), x=-120, z=894))
    return s3d.assembly("wb_band_saw_table", *parts)
