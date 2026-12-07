"""Fae mushroom-house stalk crown: six 3000 x 3000 x 3000 triangle walls in a ring.

Morgan's spec, exactly: six equilateral triangle panels (side 3000 mm, 200 thick)
standing on a hexagon whose interior spans 6000.000 mm across corners. Every wall
is vertical, so the panels meet only at the ground corners and the top rim zigzags
peak-over-side-midpoint (2598.076 mm = 1500*sqrt(3)) down to V-notches over the
corners — a paper-crown ring. Stack a second crown inverted for the "triangle
middle" interlock; the piece itself is one ring.
"""
import math

import sand3d as s3d

SIDE, T = 3000, 200
H = 1500 * math.sqrt(3)            # 2598.076... panel height = hexagon apothem
APOTHEM = H
CREAM = ("pine", "#E8DCC0")


def panel():
    """One equilateral wall slab: base along local X, apex +Z, thickness to -Y."""
    tri = s3d.poly([(-SIDE / 2, 0), (SIDE / 2, 0), (0, H)])
    slab = s3d.extrude("crown_panel", tri, T)
    s3d.material(slab, *CREAM)
    return s3d.at(slab, rx=90)     # XY triangle -> XZ wall, extrusion -> -Y thickness


def build():
    walls = None
    for k in range(6):
        phi = math.radians(30 + 60 * k)            # side midpoints of a corner-on-+X hexagon
        wall = s3d.at(panel(),
                      x=APOTHEM * math.cos(phi),
                      y=APOTHEM * math.sin(phi),
                      rz=120 + 60 * k)              # base onto the side (phi+90), apex up, thickness outward
        walls = wall if walls is None else s3d.join(walls, wall)
    return s3d.assembly("c12_fae_stalk_crown", walls)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_fae_stalk_crown.glb")
