"""Retro 9999-in-1 brick-game handheld lying flat, 78x22x168 mm."""
import sand3d as s3d

DARK = ("plastic", "#32363E")
LCD = ("light", "#8EA878")
YELLOW = ("plastic", "#F0C422")


def build():
    parts = []
    # main shell with recessed LCD bay
    shell = s3d.at(s3d.material(s3d.box("handheld_shell", 78, 168, 22), *DARK), z=0)
    bay = s3d.at(s3d.box("lcd_bay", 62, 56, 12), z=10)
    shell = s3d.cut(shell, bay)
    parts.append(shell)
    # recessed monochrome LCD
    parts.append(s3d.at(s3d.material(s3d.box("lcd_screen", 58, 52, 10), *LCD), z=10))
    # yellow D-pad cross
    parts.append(s3d.at(s3d.material(s3d.box("dpad_v", 12, 34, 10), *YELLOW), x=-18, y=32, z=22))
    parts.append(s3d.at(s3d.material(s3d.box("dpad_h", 34, 12, 10), *YELLOW), x=-18, y=32, z=22))
    # oversized rotate button
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotate_button", 20, 10), *YELLOW), x=18, y=32, z=22))
    # start/select buttons
    parts.append(s3d.at(s3d.material(s3d.box("start_button", 14, 8, 8), *YELLOW), x=-8, y=62, z=22))
    parts.append(s3d.at(s3d.material(s3d.box("select_button", 14, 8, 8), *YELLOW), x=12, y=62, z=22))
    return s3d.assembly("brick_game_handheld", *parts)
