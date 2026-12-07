"""C12 3000x3000x4100 mm gabled front-entry rambler portico bay with lantern."""
import sand3d as s3d

CONCRETE = ("concrete", "#999892")
PINE_CEIL = ("pine", "#C69A64")
BIRCH = ("birch", "#F3F0E8")
ROOF_METAL = ("painted_metal", "#373E45")
BRASS = ("brass", "#D0A248")
LANTERN_LIGHT = ("light", "#FFEFC2")

W, D, H = 3000, 3000, 4100


def build():
    parts = []
    # 750 mm concrete & pine entry deck (3000 x 3000 x 200 at z=0..200)
    deck = s3d.at(s3d.material(s3d.box("portico_entry_deck", 3000, 3000, 200), *CONCRETE), x=0, y=0, z=0)
    inlay = s3d.at(s3d.material(s3d.box("portico_pine_inlay", 2200, 2200, 24), *PINE_CEIL), x=0, y=0, z=184)
    parts.extend([deck, inlay])

    # Twin square white birch columns with molded capitals at y=-1320
    for side, cx in (("left", -1280), ("right", 1280)):
        plinth = s3d.at(s3d.material(s3d.box(f"col_plinth_{side}", 260, 260, 140), *BIRCH), x=cx, y=-1320, z=200)
        shaft = s3d.at(s3d.material(s3d.box(f"col_shaft_{side}", 200, 200, 2320), *BIRCH), x=cx, y=-1320, z=340)
        cap = s3d.at(s3d.material(s3d.box(f"col_capital_{side}", 270, 270, 140), *BIRCH), x=cx, y=-1320, z=2660)
        parts.extend([plinth, shaft, cap])

    # Header beams & open vaulted pine ceiling
    beam_l = s3d.at(s3d.material(s3d.box("portico_beam_left", 220, 2740, 240), *BIRCH), x=-1280, y=130, z=2800)
    beam_r = s3d.at(s3d.material(s3d.box("portico_beam_right", 220, 2740, 240), *BIRCH), x=1280, y=130, z=2800)
    beam_f = s3d.at(s3d.material(s3d.box("portico_beam_front", 2760, 200, 240), *BIRCH), x=0, y=-1320, z=2800)
    parts.extend([beam_l, beam_r, beam_f])

    # Symmetric 6:12 front-facing gable roof in charcoal painted_metal (z=3000..4100) + white birch pediment
    roof_l = s3d.at(
        s3d.material(s3d.box("gable_roof_left", 1640, 2990, 100), *ROOF_METAL),
        x=-740, y=0, z=3480, ry=-32,
    )
    roof_r = s3d.at(
        s3d.material(s3d.box("gable_roof_right", 1640, 2990, 100), *ROOF_METAL),
        x=740, y=0, z=3480, ry=32,
    )
    ridge = s3d.at(s3d.material(s3d.box("gable_ridge_cap", 220, 2980, 120), *ROOF_METAL), x=0, y=0, z=3980)
    pediment = s3d.at(s3d.material(s3d.box("gable_birch_pediment", 1400, 120, 620), *BIRCH), x=0, y=-1320, z=3040)
    parts.extend([roof_l, roof_r, ridge, pediment])

    # Centered brass-and-light hanging lantern
    with s3d.facets(8):
        chain = s3d.at(s3d.material(s3d.cylinder("lantern_chain", 24, 640), *BRASS), x=0, y=-300, z=3380)
        lantern = s3d.at(s3d.material(s3d.cylinder("lantern_globe", 180, 240), *LANTERN_LIGHT), x=0, y=-300, z=3160)
        parts.extend([chain, lantern])

    return s3d.assembly("c12_porch_roof_gable_entry_3x3", *parts)
