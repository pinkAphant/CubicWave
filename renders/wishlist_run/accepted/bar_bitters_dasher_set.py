"""Wooden walnut tray holding three jewel-cut bitters dasher bottles with brass tops."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#C49C42")
LIQUID = ("water", "#8C2E24")

WIDTH = 196
DEPTH = 74
HEIGHT = 148


def build():
    parts = []
    # Walnut tray seated at z=0
    tray_base = s3d.at(s3d.material(s3d.box("tray_base", WIDTH, DEPTH, 12), *WALNUT), z=0)
    rim_f = s3d.at(s3d.material(s3d.box("tray_rim_front", WIDTH, 10, 18), *WALNUT), y=-32, z=12)
    rim_b = s3d.at(s3d.material(s3d.box("tray_rim_back", WIDTH, 10, 18), *WALNUT), y=32, z=12)
    rim_l = s3d.at(s3d.material(s3d.box("tray_rim_left", 10, DEPTH - 20, 18), *WALNUT), x=-93, z=12)
    rim_r = s3d.at(s3d.material(s3d.box("tray_rim_right", 10, DEPTH - 20, 18), *WALNUT), x=93, z=12)
    parts.extend([tray_base, rim_f, rim_b, rim_l, rim_r])

    # Three jewel-cut bitters dasher bottles with brass pourer tops
    with s3d.facets(6):
        for i, bx in enumerate((-60, 0, 60)):
            bottle = s3d.at(s3d.material(s3d.cylinder(f"bitters_bottle_{i}", 44, 96), *GLASS), x=bx, z=12)
            liquid = s3d.at(s3d.material(s3d.cylinder(f"bitters_liquid_{i}", 36, 56), *LIQUID), x=bx, z=14)
            dasher = s3d.at(s3d.material(s3d.cylinder(f"brass_dasher_{i}", 24, 40), *BRASS), x=bx, z=108)
            parts.extend([bottle, liquid, dasher])

    return s3d.assembly("bar_bitters_dasher_set", *parts)
