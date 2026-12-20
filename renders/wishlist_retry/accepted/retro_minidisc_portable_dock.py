"""Sleek 1990s MiniDisc player in desktop charging cradle seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#969CA2")
BLUE = ("painted_metal", "#38689E")
LCD = ("light", "#88EEFF")
DARK = ("plastic", "#23262A")


def build():
    parts = []
    # Wedge charging cradle seated at z=0
    cradle = s3d.at(s3d.material(s3d.box("dock_cradle", 115, 105, 24), *ALU), z=0)
    parts.append(cradle)

    # Slim metallic-blue square MiniDisc player resting in cradle
    player = s3d.at(s3d.material(s3d.box("md_player", 96, 96, 18), *BLUE), z=24)
    parts.append(player)

    # Backlit LCD strip on top of player
    lcd = s3d.at(s3d.material(s3d.box("lcd_strip", 68, 22, 10), *LCD), y=18, z=42)
    parts.append(lcd)

    # Circular MiniDisc window bezel
    with s3d.facets(10):
        disc_win = s3d.at(s3d.material(s3d.cylinder("md_window", 48, 10), *DARK), x=-14, y=-14, z=42)
        parts.append(disc_win)

    return s3d.assembly("retro_minidisc_portable_dock", *parts)
