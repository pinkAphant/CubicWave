"""Rust C12 ivory skin mixing table seated at z=0: aged ivory and walnut apothecary mixing table with mortar bowl, glass flasks, and reagent shelf."""
import sand3d as s3d

IVORY = ("painted_metal", "#E8E0CF")
WALNUT = ("walnut", "#4E3222")
GLASS = ("glass", "#D8EEF2")
FLASK_LIQ = ("light", "#7CE8FF")
FLASK_LIQ2 = ("light", "#FF8C42")


def build():
    parts = []
    # Four walnut legs (60 x 60 x 820) at z=0..820
    for i, (lx, ly) in enumerate(((-300, -470), (300, -470), (-300, 470), (300, 470))):
        parts.append(s3d.at(s3d.material(s3d.box(f"walnut_leg_{i}", 60, 60, 820), *WALNUT), x=lx, y=ly, z=0))

    # Lower walnut shelf (640 x 980 x 30) at z=220..250
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 640, 980, 30), *WALNUT), x=0, y=0, z=220))

    # Ivory tabletop (700 x 1050 x 40) at z=820..860
    parts.append(s3d.at(s3d.material(s3d.box("ivory_tabletop", 700, 1050, 40), *IVORY), x=0, y=0, z=820))

    # Rear walnut reagent shelf (620 x 180 x 30) at z=1020..1050 on two 40 mm posts
    for i, sx in enumerate((-280, 280)):
        parts.append(s3d.at(s3d.material(s3d.box(f"reagent_post_{i}", 40, 40, 160), *WALNUT), x=sx, y=420, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("reagent_shelf", 620, 180, 30), *WALNUT), x=0, y=420, z=1020))

    # Hollowed mortar bowl (d=180, h=120) at x=-180, y=-220, z=860..980
    with s3d.facets(8):
        mortar_outer = s3d.cylinder("mortar_outer", 180, 120)
        mortar_cut = s3d.at(s3d.cylinder("mortar_cut", 130, 100), z=30)
        mortar = s3d.cut(mortar_outer, mortar_cut)
        parts.append(s3d.at(s3d.material(mortar, *IVORY), x=-180, y=-220, z=860))

        # Two glass reagent flasks (d=90, h=160) with glowing liquid cores at x=120/240, y=420, z=1050..1210
        for i, (fx, mat) in enumerate(((120, FLASK_LIQ), (240, FLASK_LIQ2))):
            flask_outer = s3d.cylinder(f"flask_outer_{i}", 90, 160)
            flask_cut = s3d.at(s3d.cylinder(f"flask_cut_{i}", 64, 140), z=20)
            flask = s3d.cut(flask_outer, flask_cut)
            parts.append(s3d.at(s3d.material(flask, *GLASS), x=fx, y=420, z=1050))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_liquid_{i}", 60, 90), *mat), x=fx, y=420, z=1070))

    return s3d.assembly("c12_ivory_mixing_table", *parts)
