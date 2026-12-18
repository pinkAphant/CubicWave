"""Wooden walnut tray holding three jewel-cut bitters dasher bottles with brass pourer tops."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#C49C42")
RED = ("glass", "#B82222")
GREEN = ("glass", "#1E6B3A")
AMBER = ("glass", "#C87A22")


def build():
    parts = []
    # Wooden tray seated at z=0 (196 x 74 x 18)
    tray = s3d.at(s3d.material(s3d.box("bitters_tray", 196, 74, 18), *WALNUT), z=0)
    parts.append(tray)

    # Three jewel-cut bitters dasher bottles with brass pourer tops
    with s3d.facets(8):
        for i, (bx, mat) in enumerate(((-60, RED), (0, GREEN), (60, AMBER))):
            bottle = s3d.at(s3d.material(s3d.cylinder(f"bitters_bottle_{i}", 44, 96), *mat), x=bx, z=18)
            pourer = s3d.at(s3d.material(s3d.cone(f"brass_pourer_{i}", 24, 34, d2=10), *BRASS), x=bx, z=114)
            parts.extend([bottle, pourer])

    return s3d.assembly("bar_bitters_dasher_set", *parts)
