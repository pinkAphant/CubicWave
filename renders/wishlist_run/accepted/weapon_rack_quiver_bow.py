"""Archer Bow & Quiver Stand 820x380x1520 mm seated at z=0: pine upright stand with curved horn pegs holding two recurve oak bows and a leather arrow quiver (s3d.facets(8))."""
import sand3d as s3d

PINE = ("pine", "#A87C4C")
OAK = ("oak", "#6E482C")
LEATHER = ("leather", "#5A3824")
BRASS = ("brass", "#C9A24A")


def build():
    parts = []
    # upright stand: two side posts + crossbars
    for sx in (-380, 380):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_post_{sx}", 40, 40, 1520), *PINE), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_foot", 820, 380, 40), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_low", 760, 30, 40), *PINE), z=520))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_high", 760, 30, 40), *PINE), z=1240))
    # curved horn pegs on the posts
    for sx in (-380, 380):
        for z in (560, 1280):
            parts.append(s3d.at(s3d.material(s3d.box(f"horn_peg_{sx}_{z}", 60, 60, 24), *OAK), x=sx, z=z))
    # two recurve bows: vertical limbs with recurved tips
    for i, bx in enumerate((-200, 200)):
        parts.append(s3d.at(s3d.material(s3d.box(f"bow_limb_{i}", 34, 34, 1180), *OAK), x=bx, z=170))
        parts.append(s3d.at(s3d.material(s3d.box(f"bow_recurve_lo_{i}", 34, 90, 34), *OAK), x=bx, y=-30, z=170))
        parts.append(s3d.at(s3d.material(s3d.box(f"bow_recurve_hi_{i}", 34, 90, 34), *OAK), x=bx, y=-30, z=1316))
        parts.append(s3d.at(s3d.material(s3d.box(f"bow_grip_{i}", 44, 44, 200), *LEATHER), x=bx, z=660))
    # leather arrow quiver with brass rim and arrow shafts
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("quiver_body", 150, 420), *LEATHER), x=300, z=40))
        parts.append(s3d.at(s3d.material(s3d.torus("quiver_rim", 150, 24), *BRASS), x=300, z=440))
    for j in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"arrow_shaft_{j}", 12, 12, 300), *OAK), x=270 + j * 20, z=440))
    return s3d.assembly("weapon_rack_quiver_bow", *parts)
