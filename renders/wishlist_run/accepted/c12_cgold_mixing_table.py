"""Royal cobalt and leaf-gold apothecary mixing table with mortar, flasks, and shelf."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("brass", "#E0B441")
GLASS = ("glass", "#D8EEF2")
REAGENT = ("light", "#48E8FF")
CERAMIC = ("ceramic", "#F2EFE8")

WIDTH = 700
DEPTH = 1050
HEIGHT = 1300


def build():
    parts = []
    # Four cobalt legs at z=0..860
    with s3d.facets(8):
        for lx in (-300, 300):
            for ly in (-475, 475):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"table_leg_{lx}_{ly}", 48, 860), *COBALT), x=lx, y=ly, z=0))

    # Lower reagent shelf at z=240..270
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 620, 970, 30), *COBALT), z=240))

    # Main cobalt tabletop at z=860..900
    parts.append(s3d.at(s3d.material(s3d.box("tabletop", WIDTH, DEPTH, 40), *COBALT), z=860))

    # Gold-trimmed backboard rising to z=1300
    parts.append(s3d.at(s3d.material(s3d.box("backboard", WIDTH, 36, 400), *COBALT), y=495, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("backboard_gold_cap", WIDTH, 44, 24), *GOLD), y=495, z=1276))

    # Mortar bowl on left (-X)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mortar_foot", 140, 30), *CERAMIC), x=-180, y=-120, z=900))
        parts.append(s3d.at(s3d.material(s3d.cone("mortar_bowl", 110, 160, d2=220), *CERAMIC), x=-180, y=-120, z=930))

    # Three glowing reagent flasks on right (+X)
    with s3d.facets(8):
        for i, fx in enumerate((100, 200, 300)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{i}", 76, 180), *GLASS), x=fx, y=120, z=900))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reagent_{i}", 60, 110), *REAGENT), x=fx, y=120, z=910))

    return s3d.assembly("c12_cgold_mixing_table", *parts)
