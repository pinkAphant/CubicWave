"""Thick evergreen holiday wall wreath with pine wedges, holly berries, and red velvet bow."""
import math
import sand3d as s3d

RING_DIA = 372
TUBE_DIA = 108

LEAF_MAIN = ("leaf", "#285E3B")
LEAF_DARK = ("leaf", "#1B4429")
BERRY = ("glossy_plastic", "#D9322C")
BOW_RED = ("velvet", "#C4292B")


def build():
    parts = []
    ring_cz = 280
    with s3d.facets(12):
        wreath_ring = s3d.material(s3d.torus("wreath_torus", RING_DIA, TUBE_DIA), *LEAF_MAIN)
        parts.append(s3d.at(wreath_ring, z=ring_cz, rx=90))

    # Staggered chunky darker pine-needle leaf wedges around the ring
    r_mid = RING_DIA // 2
    for i in range(8):
        ang = 45 * i + 18
        rad = math.radians(ang)
        wx = int(round(r_mid * math.cos(rad)))
        wz = ring_cz + int(round(r_mid * math.sin(rad)))
        wedge_leaf = s3d.material(s3d.wedge(f"pine_wedge_{i+1}", 44, 28, 64, top=10), *LEAF_DARK)
        parts.append(s3d.at(wedge_leaf, x=wx, y=-28, z=wz - 24, ry=ang))

    # Crimson holly berry clusters (embedded into front of torus at y = -46)
    for c_idx, c_ang in enumerate((55, 135, 315), 1):
        rad = math.radians(c_ang)
        bx = int(round(r_mid * math.cos(rad)))
        bz = ring_cz + int(round(r_mid * math.sin(rad)))
        for j, (dx, dz) in enumerate(((-12, 8), (12, 8), (0, -10)), 1):
            berry = s3d.material(s3d.box(f"holly_berry_{c_idx}_{j}", 18, 36, 18), *BERRY)
            parts.append(s3d.at(berry, x=bx + dx, y=-38, z=bz + dz))

    # Big red velvet bow + twin trailing ribbon tails at the bottom (z = 0..110)
    parts.append(s3d.at(s3d.material(s3d.box("bow_knot", 40, 36, 36), *BOW_RED), y=-42, z=78))
    parts.append(s3d.at(s3d.material(s3d.wedge("bow_loop_left", 74, 28, 48, top=14), *BOW_RED), x=-54, y=-42, z=74, rz=180))
    parts.append(s3d.at(s3d.material(s3d.wedge("bow_loop_right", 74, 28, 48, top=14), *BOW_RED), x=54, y=-42, z=74))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_tail_left", 28, 14, 84), *BOW_RED), x=-28, y=-40, z=0, ry=14))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_tail_right", 28, 14, 84), *BOW_RED), x=28, y=-46, z=0, ry=-14))

    return s3d.assembly("hol_wreath_holiday", *parts)
