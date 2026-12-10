"""Shenmue PS2-style yokosuka_plaster townhouse facade seated at z=0."""
import sand3d as s3d

PLASTER = ("concrete", "#E6DCC8")
HINOKI = ("walnut", "#4A3222")
TILE = ("ceramic", "#2E3440")
GLASS = ("glass", "#7FA6B8")
STONE = ("rock", "#7A7C80")

WIDTH = 2400
DEPTH = 900
HEIGHT = 2600


def build():
    parts = []
    # Stone plinth base at z=0 .. 160
    plinth = s3d.at(s3d.material(s3d.box("stone_plinth", WIDTH, DEPTH, 160), *STONE), z=0)
    parts.append(plinth)

    # Main plaster wall (z=160 .. 2360) with recessed doorway cut on left
    wall_raw = s3d.at(s3d.material(s3d.box("plaster_wall", WIDTH, 240, HEIGHT - 160), *PLASTER), z=160)
    door_cut = s3d.at(s3d.box("door_cut", 820, 300, 1960), x=-620, y=0, z=160)
    wall = s3d.cut(wall_raw, door_cut)
    parts.append(wall)

    # Recessed dark hinoki doorway frame & door panel
    door_frame = s3d.at(s3d.material(s3d.box("door_frame", 880, 60, 2020), *HINOKI), x=-620, y=60, z=160)
    door_panel = s3d.at(s3d.material(s3d.box("door_panel", 740, 36, 1880), *HINOKI), x=-620, y=90, z=160)
    parts.extend([door_frame, door_panel])

    # Right-side mullioned upper window (z=1360..2160)
    win_frame = s3d.at(s3d.material(s3d.box("upper_window_frame", 960, 60, 800), *HINOKI), x=520, y=130, z=1360)
    win_glass = s3d.at(s3d.material(s3d.box("upper_window_glass", 840, 20, 680), *GLASS), x=520, y=140, z=1420)
    mullion_v = s3d.at(s3d.material(s3d.box("window_mullion_v", 44, 30, 680), *HINOKI), x=520, y=155, z=1420)
    mullion_h = s3d.at(s3d.material(s3d.box("window_mullion_h", 840, 30, 44), *HINOKI), x=520, y=155, z=1740)
    parts.extend([win_frame, win_glass, mullion_v, mullion_h])

    # Projecting tiled eave roof at top (z=2360..2600)
    eave_beam = s3d.at(s3d.material(s3d.box("eave_hinoki_beam", WIDTH, DEPTH, 80), *HINOKI), z=2360)
    roof_tile = s3d.at(s3d.material(s3d.box("eave_tile_roof", WIDTH + 40, DEPTH + 40, 160), *TILE), z=2440)
    parts.extend([eave_beam, roof_tile])

    return s3d.assembly("shenmue_yoko_townhouse_facade", *parts)
