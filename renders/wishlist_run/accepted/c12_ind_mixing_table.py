"""Rust C12 industrial skin mixing table seated at z=0: safety orange and dark slate apothecary mixing table with mortar bowl, glass flasks, and reagent shelf.

Envelope: 1300 x 700 x 1050 mm (X x Y x Z).
"""
import sand3d as s3d

SLATE = ("painted_metal", "#2F353B")
ORANGE = ("painted_metal", "#F06418")
STEEL = ("brushed_steel", "#AEB6BE")
GLASS = ("glass", "#DCEBF2")
CHEM = ("glass", "#38E89E")
CHEM2 = ("glass", "#FFB84D")

TOP_Z = 900


def build():
    parts = []
    # Four slate legs at z=0..860
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-600, -300), (600, -300), (-600, 300), (600, 300))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("table_leg_%d" % i, 48, TOP_Z - 40), *SLATE), x=lx, y=ly, z=0))

    # Lower reagent shelf at z=260..290
    parts.append(s3d.at(s3d.material(s3d.box("reagent_shelf", 1200, 560, 30), *SLATE), z=260))

    # Main worktop at z=860..900
    parts.append(s3d.at(s3d.material(s3d.box("worktop", 1300, 700, 40), *SLATE), z=TOP_Z - 40))

    # Safety-orange raised splashback rail along rear edge (+Y)
    parts.append(s3d.at(s3d.material(s3d.box("splashback_rail", 1300, 30, 150), *ORANGE), y=335, z=TOP_Z))

    with s3d.facets(8):
        # Mortar bowl on left worktop
        parts.append(s3d.at(s3d.material(s3d.cylinder("mortar_bowl", 180, 120), *STEEL), x=-420, y=40, z=TOP_Z))
        # Three glass reagent flasks on right worktop
        for i, fx in enumerate((220, 360, 500)):
            parts.append(s3d.at(s3d.material(s3d.cylinder("reagent_flask_%d" % i, 90, 180), *GLASS), x=fx, y=60, z=TOP_Z))
            parts.append(s3d.at(s3d.material(s3d.cylinder("reagent_liquid_%d" % i, 74, 110), *(CHEM if i % 2 == 0 else CHEM2)), x=fx, y=60, z=TOP_Z + 10))

    return s3d.assembly("c12_ind_mixing_table", *parts)
