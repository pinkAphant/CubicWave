"""sd_maple_wreath_wood_welcome_plaque — 640x110x640 mm farmhouse harvest hoop wreath.

Oak flat hoop ring (s3d.facets(12)), centered pine slatted wood cross-plaque,
buffalo-check fabric bow, and leaf corner sprigs.
"""
import sand3d as s3d

OAK = ("oak", "#7A5230")
PINE = ("pine", "#E2D6C0")
BOW = ("fabric", "#B84824")
LEAF = ("leaf", "#C45E24")

HOOP_D = 640
HOOP_T = 40


def build():
    parts = []
    with s3d.facets(12):
        hoop = s3d.at(s3d.torus("oak_hoop", HOOP_D - HOOP_T, HOOP_T), z=HOOP_D // 2, rx=90)
        parts.append(s3d.material(hoop, *OAK))

    # Pine slatted cross-plaque seated against the hoop's inner bottom.
    plaque = s3d.at(s3d.box("pine_plaque", 300, 16, 120), y=-14, z=40)
    parts.append(s3d.material(plaque, *PINE))
    for i, sx in enumerate((-1, 1)):
        slat = s3d.at(s3d.box(f"plaque_slat_{i}", 26, 12, 120), x=sx * 110, y=-24, z=40)
        parts.append(s3d.material(slat, *PINE))

    # Buffalo-check bow at the plaque center.
    bow_knot = s3d.at(s3d.box("bow_knot", 44, 26, 44), y=-30, z=78)
    parts.append(s3d.material(bow_knot, *BOW))
    for i, sx in enumerate((-1, 1)):
        loop = s3d.at(s3d.box(f"bow_loop_{i}", 90, 20, 60), x=sx * 66, y=-26, z=70)
        parts.append(s3d.material(loop, *BOW))
        tail = s3d.at(s3d.box(f"bow_tail_{i}", 34, 14, 90), x=sx * 40, y=-22, z=0)
        parts.append(s3d.material(tail, *BOW))

    # Leaf corner sprigs on the hoop.
    for i, (sx, sz) in enumerate(((-1, 0), (1, 0), (0, -1), (0, 1))):
        sprig = s3d.at(s3d.box(f"leaf_sprig_{i}", 60, 14, 60),
                       x=sx * (HOOP_D // 2 - 40), z=HOOP_D // 2 + sz * (HOOP_D // 2 - 40))
        parts.append(s3d.material(sprig, *LEAF))
    return s3d.assembly("sd_maple_wreath_wood_welcome_plaque", *parts)
