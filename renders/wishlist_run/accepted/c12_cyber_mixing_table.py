"""Rust C12 cyber skin mixing table seated at z=0: electric violet and chrome apothecary mixing table with mortar bowl, glass flasks, and reagent shelf."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
GLASS = ("glass", "#BFE8FF")
FLASK_LIQ = ("light", "#39FF14")
FLASK_LIQ2 = ("light", "#FF2BD6")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Four chrome legs at z=0..860
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-310, -485), (310, -485), (-310, 485), (310, 485))):
            leg = s3d.at(s3d.cylinder("chrome_leg_%d" % i, 44, 860), x=lx, y=ly, z=0)
            parts.append(s3d.material(leg, *CHROME))

    # Violet tabletop slab at z=860..900
    top = s3d.at(s3d.box("violet_tabletop", 700, 1050, 40), z=860)
    parts.append(s3d.material(top, *VIOLET))

    # Lower violet shelf at z=240..280
    shelf = s3d.at(s3d.box("lower_shelf", 620, 970, 40), z=240)
    parts.append(s3d.material(shelf, *VIOLET))

    # Mortar bowl on tabletop (hollowed cylinder)
    with s3d.facets(8):
        mortar_outer = s3d.at(s3d.cylinder("mortar_bowl", 160, 110), x=-180, y=-260, z=900)
        mortar_cut = s3d.at(s3d.cylinder("mortar_cut", 120, 90), x=-180, y=-260, z=930)
        mortar = s3d.cut(mortar_outer, mortar_cut)
        parts.append(s3d.material(mortar, *CHROME))

        # Pestle resting beside mortar
        pestle = s3d.at(s3d.cylinder("pestle_rod", 28, 140), x=-40, y=-260, z=914, ry=75)
        parts.append(s3d.material(pestle, *BRASS))

        # Three glass reagent flasks on lower shelf
        for i, fx in enumerate((-180, 0, 180)):
            flask = s3d.at(s3d.cylinder("reagent_flask_%d" % i, 90, 180), x=fx, y=200, z=280)
            parts.append(s3d.material(flask, *GLASS))
            liq = s3d.at(s3d.cylinder("flask_liquid_%d" % i, 70, 100), x=fx, y=200, z=290)
            mat = FLASK_LIQ if i % 2 == 0 else FLASK_LIQ2
            parts.append(s3d.material(liq, *mat))

    return s3d.assembly("c12_cyber_mixing_table", *parts)
