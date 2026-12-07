"""Fae mushroom-house roof collar: six hip panels closing the crown V-notches
plus a hexagonal seat ring giving the cap a continuous, satisfying seat.

WO-FAE-006. The crown (c12_fae_stalk_crown) is six 3000 mm triangle walls
whose top rim zigzags: apexes at 1500*sqrt(3) over the side midpoints,
V-notches over the six ground corners. The cap (c12_fae_cap) sat on the six
apex POINTS with open sky under its rim. This collar:

- hip_k: the sloped triangular plane through ground corner C_k and the two
  adjacent apexes A_{k-1}, A_k. It shares its two upper edges with the wall
  panels' top edges exactly (flush outer face) and closes the notch with a
  hip plane leaning over the corner, 200 thick, offset plan-inward so its
  outer face stays on the true plane and nothing pokes past the cap rim.
- seat_k: trapezoid ring segment from the apex chord A_k..A_{k+1} (inner
  hexagon through the six apexes, radius 1500*sqrt(3)) out to the rim
  hexagon V_k..V_{k+1} (radius 3000, exactly the cap drum rim), 200 thick,
  top face at exactly 1500*sqrt(3) — the cap's continuous seat.

All vertices are exact Z[1/2, sqrt(3)] millimetres; the piece passes the
c12 gate (footprint lattice + 30-degree yaw vocabulary).
"""
import math

import sand3d as s3d

SIDE = 3000
H = 1500 * math.sqrt(3)          # 2598.076... apex height = hexagon apothem
T = 200                          # wall/collar thickness
R_OUT = 3000                     # rim hexagon radius (= cap drum rim)
CREAM = ("pine", "#E8DCC0")


def polar(r, deg):
    a = math.radians(deg)
    return (r * math.cos(a), r * math.sin(a))


def apex(k):
    """Wall k apex: over side-k midpoint, angle 30 + 60k, plan radius H."""
    return polar(H, 30 + 60 * k) + (H,)


def corner(k):
    """Ground corner k: angle 60k, radius 3000, z = 0."""
    return polar(R_OUT, 60 * k) + (0.0,)


def hip(k):
    """Sloped notch-fill prism at corner k: C_k, A_{k-1}, A_k + plan-inward copy."""
    c = corner(k)
    tri = [c, apex(k - 1), apex(k)]
    inward = polar(-T, 60 * k)   # horizontal, toward the house axis
    inner = [(p[0] + inward[0], p[1] + inward[1], p[2]) for p in tri]
    h = s3d.hull(f"collar_hip_{k}", tri + inner)
    s3d.material(h, *CREAM)
    return h


def seat(k):
    """Trapezoid ring segment k: outer edge V_k..V_{k+1}, inner A_k..A_{k+1}."""
    lo, hi = H - T, H
    outer = [polar(R_OUT, 60 * k), polar(R_OUT, 60 * k + 60)]
    inner = [polar(H, 30 + 60 * k), polar(H, 90 + 60 * k)]
    pts = [(x, y, lo) for x, y in outer + inner] + [(x, y, hi) for x, y in outer + inner]
    s = s3d.hull(f"collar_seat_{k}", pts)
    s3d.material(s, *CREAM)
    return s


def build():
    parts = []
    for k in range(6):
        parts.append(hip(k))
        parts.append(seat(k))
    return s3d.assembly("c12_fae_collar", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_fae_collar.glb")
