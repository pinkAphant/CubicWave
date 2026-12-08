"""Copper-foil stained glass crafting station with suncatcher panel and copper tape dispenser."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
GLASS_RED = ("glass", "#FF595E")
GLASS_GOLD = ("glass", "#FFCA3A")
GLASS_BLUE = ("glass", "#2A68C8")
COPPER = ("copper", "#C87338")


def build():
    parts = []
    # Oak jig board base (280 x 180 x 24 at z=0)
    jig_board = s3d.at(s3d.material(s3d.box("oak_jig_board", 280, 180, 24), *OAK), z=0)
    parts.append(jig_board)

    # Colorful glass diamond suncatcher panel standing upright on easel block
    easel = s3d.at(s3d.material(s3d.box("panel_easel_block", 120, 44, 32), *OAK), x=-40, y=10, z=24)
    parts.append(easel)

    with s3d.facets(8):
        panel_frame = s3d.at(s3d.material(s3d.box("suncatcher_frame", 160, 12, 160), *COPPER), x=-40, y=10, z=56)
        pane_red = s3d.at(s3d.material(s3d.box("glass_pane_red", 140, 14, 140), *GLASS_RED), x=-40, y=10, z=66)
        parts.extend([panel_frame, pane_red])

        # Gold and blue diamond glass inserts
        dia_gold = s3d.at(s3d.material(s3d.box("glass_diamond_gold", 64, 18, 64), *GLASS_GOLD), x=-40, y=10, z=104, ry=45)
        dia_blue = s3d.at(s3d.material(s3d.box("glass_diamond_blue", 44, 22, 44), *GLASS_BLUE), x=-40, y=10, z=114, ry=45)
        parts.extend([dia_gold, dia_blue])

        # Copper foil tape roll on stand
        foil_roll = s3d.at(s3d.material(s3d.cylinder("copper_foil_roll", 76, 48), *COPPER), x=90, y=0, z=24)
        parts.append(foil_roll)

    return s3d.assembly("hobby_stained_glass_foil_stand", *parts)
