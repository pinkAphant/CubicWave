"""Round red zippered holiday wreath storage tote with handles and label pocket."""
import sand3d as s3d

RED = ("velvet", "#B82525")
ZIP = ("plastic", "#1E2226")
GLASS = ("glass", "#E6F4F8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tote_drum", 620, 150), *RED), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("zipper_track", 628, 16), *ZIP), z=150))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tote_lid", 612, 14), *RED), z=166))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_left", 24, 120), *ZIP), x=-290, z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_right", 24, 120), *ZIP), x=290, z=60))
        parts.append(s3d.at(s3d.material(s3d.box("handle_grip_left", 24, 24, 120), *ZIP), x=-290, z=120))
        parts.append(s3d.at(s3d.material(s3d.box("handle_grip_right", 24, 24, 120), *ZIP), x=290, z=120))
        parts.append(s3d.at(s3d.material(s3d.box("label_pocket", 140, 12, 90), *GLASS), y=-310, z=40))
    return s3d.assembly("xmas_wreath_storage_bag_zip", *parts)
