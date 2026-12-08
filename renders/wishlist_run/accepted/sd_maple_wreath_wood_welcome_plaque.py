"""sd_maple_wreath_wood_welcome_plaque — 640x110x640 mm farmhouse harvest hoop wreath.

Oak flat hoop ring (s3d.facets(12)), centered pine slatted wood cross-plaque,
buffalo-check fabric bow, and leaf corner sprigs.
"""
import sand3d as s3d

OAK = ("oak", "#7A5230")
PINE = ("pine", "#E2D6C0")
BOW = ("fabric", "#B84824")
LEAF = ("leaf", "#C45E24")


def build():
    parts = []
    with s3d.facets(12):
        hoop = s3d.at(s3d.torus("oak_hoop", 560, 40), z=320, rx=90)
        parts.append(s3d.material(hoop, *OAK))

    # pine slatted cross-plaque seated on the hoop bottom
    plaque = s3d.at(s3d.box("pine_plaque", 300, 24, 120), y=-20, z=260)
    parts.append(s3d.material(plaque, *PINE))
    for i, sx in enumerate((-1, 1)):
        slat = s3d.at(s3d.box(f"plaque_slat_{i}", 260, 12, 26), y=-32, z=290 + sx * 30)
        parts.append(s3d.material(slat, *OAK))

    # buffalo-check bow at the plaque center
    bow_knot = s3d.at(s3d.box("bow_knot", 44, 30, 44), y=-40, z=300)
    parts.append(s3d.material(bow_knot, *BOW))
    for i, sx in enumerate((-1, 1)):
        loop = s3d.at(s3d.box(f"bow_loop_{i}", 90, 20, 60), x=sx * 65, y=-36, z=292)
        parts.append(s3d.material(loop, *BOW))

    # leaf corner sprigs on the hoop
    for i, (sx, sz) in enumerate(((-1, 0), (1, 0), (0, 1))):
        sprig = s3d.at(s3d.box(f"leaf_sprig_{i}", 60, 16, 60), x=sx * 250, z=320 + sz * 250)
        parts.append(s3d.material(sprig, *LEAF))

    return s3d.assembly("sd_maple_wreath_wood_welcome_plaque", *parts)
