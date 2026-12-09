"""Carved walnut altar offering table with brass candlesticks, fruit bowl, and censer."""
import sand3d as s3d

WALNUT = ("walnut", "#4F2D1B")
BRASS = ("brass", "#D6A84A")
CERAMIC = ("ceramic", "#E8E2D4")
FRUIT_RED = ("glossy_plastic", "#C9342C")
FRUIT_GOLD = ("glossy_plastic", "#E0A832")


def build():
    parts = []
    # Four carved walnut legs (60 x 60 x 820 at z=0..820)
    for lx in (-540, 540):
        for ly in (-250, 250):
            parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{lx}_{ly}", 60, 60, 820), *WALNUT), x=lx, y=ly, z=0))

    # Apron rails connecting legs
    parts.append(s3d.at(s3d.material(s3d.box("apron_front", 1020, 36, 120), *WALNUT), y=-250, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("apron_back", 1020, 36, 120), *WALNUT), y=250, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("apron_left", 36, 440, 120), *WALNUT), x=-540, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("apron_right", 36, 440, 120), *WALNUT), x=540, z=700))

    # Thick walnut tabletop (1200 x 620 x 40 at z=820..860)
    top = s3d.at(s3d.material(s3d.box("tabletop", 1200, 620, 40), *WALNUT), z=820)
    parts.append(top)

    # Twin brass candlesticks (z=860..920)
    with s3d.facets(8):
        for cx in (-420, 420):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_base_{cx}", 110, 20), *BRASS), x=cx, y=120, z=860))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_stem_{cx}", 28, 40), *BRASS), x=cx, y=120, z=880))

        # Fruit pyramid bowl (hollowed ceramic)
        bowl_outer = s3d.at(s3d.material(s3d.cylinder("fruit_bowl", 260, 60), *CERAMIC), x=0, y=0, z=860)
        bowl_cut = s3d.at(s3d.cylinder("fruit_bowl_cut", 220, 50), x=0, y=0, z=870)
        parts.append(s3d.cut(bowl_outer, bowl_cut))

        for fx, fy in ((-50, -30), (50, -30), (0, 40), (0, 0)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"fruit_{fx}_{fy}", 70), *FRUIT_RED), x=fx, y=fy, z=870))

        # Brass incense censer with domed lid
        parts.append(s3d.at(s3d.material(s3d.cylinder("censer_body", 140, 40), *BRASS), x=240, y=-60, z=860))
        parts.append(s3d.at(s3d.material(s3d.dome("censer_lid", 140, 20), *BRASS), x=240, y=-60, z=900))

    return s3d.assembly("wf_lny_incense_offering_table", *parts)
