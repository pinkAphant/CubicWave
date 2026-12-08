"""Hexagonal brass 6-bottle countertop wine rack seated at z=0 holding four horizontal wine bottles."""
import math
import sand3d as s3d

BRASS = ("brass", "#C49C42")
GLASS = ("glass", "#2C5838")


def build():
    parts = []
    # Hexagonal brass base plate at z=0 (360 x 240 x 24)
    hex_pts = []
    for i in range(6):
        ang = math.radians(60 * i)
        hx = round(180 * math.cos(ang))
        hy = round(120 * math.sin(ang))
        hex_pts.append((hx, hy))
    base = s3d.at(s3d.material(s3d.extrude("hex_base", s3d.poly(hex_pts), 24), *BRASS), z=0)
    parts.append(base)

    # 6 brass hexagonal cradle rings (3 left at x=-120, 3 right at x=+120)
    with s3d.facets(6):
        for i, rz in enumerate((70, 140, 210)):
            for side, cx in enumerate((-120, 120)):
                ring = s3d.at(
                    s3d.material(s3d.tube(f"cradle_ring_{i}_{side}", 76, 56, 24), *BRASS),
                    x=cx,
                    z=rz,
                    ry=90,
                )
                parts.append(ring)

    # 4 horizontal dark-green glass wine bottles resting in cradles
    with s3d.facets(8):
        for i, (cx, rz) in enumerate(((-120, 70), (120, 70), (-120, 140), (120, 140))):
            bottle = s3d.at(
                s3d.material(s3d.cylinder(f"wine_bottle_{i}", 52, 220), *GLASS),
                x=cx - 110,
                z=rz,
                ry=90,
            )
            parts.append(bottle)

    return s3d.assembly("wine_rack_honeycomb_6", *parts)
