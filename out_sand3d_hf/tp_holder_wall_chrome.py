"""Wall-mounted chrome toilet paper holder with full roll 175x115x130mm, wall back +Y."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DD")
PAPER = ("fabric", "#F5F4F0")


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-64, 64):
            parts.append(s3d.at(s3d.material(s3d.cylinder(
                f"wall_rosette_{sx}", 48, 12), *CHROME), x=sx, y=48, z=95, rx=90))
            parts.append(s3d.at(s3d.material(s3d.box(
                f"projecting_arm_{sx}", 20, 62, 20), *CHROME), x=sx, y=13, z=95))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder(
            "paper_roll", 115, 106), *PAPER), y=53, z=95, rx=90))
        parts.append(s3d.material(s3d.wire(
            "spring_spindle", [(-71, 0, 95), (71, 0, 95)], 12), *CHROME))
        parts.append(s3d.at(s3d.material(s3d.box(
            "hanging_sheet_tail", 96, 10, 90), *PAPER), y=-57, z=22))
    return s3d.assembly("tp_holder_wall_chrome", *parts)
