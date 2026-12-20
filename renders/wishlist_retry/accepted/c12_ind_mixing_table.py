"""Rust C12 industrial skin mixing table seated at z=0: safety orange and dark slate apothecary mixing table with mortar bowl, glass flasks, and reagent shelf.

Envelope: 1300 x 700 x 1050 mm (X x Y x Z).
"""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("painted_metal", "#2F353B")
STEEL = ("brushed_steel", "#AEB6BE")
GLASS = ("glass", "#DFF2F6")
CHEM = ("glass", "#38E89E")
CHEM2 = ("glass", "#FF5DA2")

W, D, H = 1300, 700, 1050


def build():
    parts = []
    # Four slate legs at z=0..860
    for sx in (-610, 610):
        for sy in (-310, 310):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 860), *SLATE), x=sx, y=sy, z=0))

    # Lower reagent shelf at z=260..290
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1220, 620, 30), *SLATE), x=0, y=0, z=260))

    # Main worktop at z=860..900
    top = s3d.at(s3d.material(s3d.box("worktop", W, D, 40), *ORANGE), x=0, y=0, z=860)
    parts.append(top)

    # Rear splashback at z=900..1050
    parts.append(s3d.at(s3d.material(s3d.box("splashback", W, 30, 150), *SLATE), x=0, y=335, z=900))

    # Mortar bowl on left worktop (z=900..1020)
    with s3d.facets(8):
        mortar = s3d.at(s3d.material(s3d.cylinder("mortar_bowl", 200, 120), *STEEL), x=-420, y=-40, z=900)
        parts.append(mortar)

        # Three glass reagent flasks on right worktop (z=900..1040)
        for i, (fx, mat) in enumerate(((280, CHEM), (400, CHEM2), (520, CHEM))):
            flask = s3d.at(s3d.material(s3d.cylinder(f"reagent_flask_{i}", 90, 140), *mat), x=fx, y=40, z=900)
            parts.append(flask)

    return s3d.assembly("c12_ind_mixing_table", *parts)
