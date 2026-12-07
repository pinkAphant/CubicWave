"""Pack of four AA alkaline batteries in a clear organizer tray (68x56x18 mm)."""
import sand3d as s3d

TRAY = ("glass", "#DCE8EE")
COPPER = ("copper", "#C87338")
BLACK = ("plastic", "#1E2024")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = [s3d.chamfer(s3d.material(s3d.box("aa_tray", 68, 56, 8), *TRAY), 1)]
    with s3d.facets(10):
        for i, bx in enumerate((-22, -7, 8, 23)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"aa_body_{i}", 14, 34), *BLACK), x=bx, y=-24, z=9, rx=-90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"aa_top_{i}", 14, 14), *COPPER), x=bx, y=10, z=9, rx=-90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"aa_nub_{i}", 5, 3), *CHROME), x=bx, y=24, z=9, rx=-90))
    return s3d.assembly("junk_battery_pack_aa_4", *parts)
