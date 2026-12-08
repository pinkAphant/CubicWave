"""Sleek 1990s MiniDisc player in desktop charging cradle seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#969CA2")
BLUE = ("painted_metal", "#38689E")
LCD = ("light", "#88EEFF")
DARK = ("plastic", "#22252A")


def build():
    parts = []
    # Wedge aluminium desktop charging cradle (115 x 105 x 22)
    parts.append(s3d.at(s3d.material(s3d.box("dock_base", 115, 105, 14), *ALU), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("dock_back", 115, 22, 46), *ALU), y=41, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("dock_side_l", 12, 83, 34), *ALU), x=-51, y=-11, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("dock_side_r", 12, 83, 34), *ALU), x=51, y=-11, z=14))

    # Slim metallic-blue square MiniDisc player seated in cradle
    parts.append(s3d.at(s3d.material(s3d.box("md_player", 86, 86, 18), *BLUE), y=-4, z=14))
    # Backlit LCD strip on top of player
    parts.append(s3d.at(s3d.material(s3d.box("lcd_screen", 56, 22, 10), *LCD), y=14, z=32))
    # Circular MiniDisc window
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("md_window", 42, 10), *DARK), x=-8, y=-18, z=32))

    return s3d.assembly("retro_minidisc_portable_dock", *parts)
