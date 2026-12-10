"""Shenmue PS2-style arcade_retro townhouse facade seated at z=0."""
import sand3d as s3d

MUSTARD = ("concrete", "#D4A84F")
BURGUNDY = ("painted_metal", "#7A2626")
WOOD = ("walnut", "#5A3822")
GLASS = ("glass", "#9AD4E8")
TILE = ("ceramic", "#3A4252")
CONCRETE = ("concrete", "#8A8580")

WIDTH = 2400
DEPTH = 900
HEIGHT = 2600


def build():
    parts = []
    # Stepped concrete threshold plinth at z=0
    plinth = s3d.at(s3d.material(s3d.box("threshold_plinth", WIDTH, DEPTH, 120), *CONCRETE), z=0)
    parts.append(plinth)

    # Main stucco wall (z=120..2420) with recessed doorway cut on left
    wall_raw = s3d.at(s3d.material(s3d.box("townhouse_stucco_wall", WIDTH, 240, HEIGHT - 120), *MUSTARD), x=0, y=60, z=120)
    door_cut = s3d.at(s3d.box("doorway_cut", 860, 320, 1960), x=-580, y=60, z=120)
    wall = s3d.cut(wall_raw, door_cut)
    parts.append(wall)

    # Recessed burgundy wooden front door + brass knob
    door_frame = s3d.at(s3d.material(s3d.box("door_frame", 900, 280, 2000), *BURGUNDY), x=-580, y=60, z=120)
    door_frame_cut = s3d.at(s3d.box("door_frame_cut", 780, 340, 1900), x=-580, y=60, z=120)
    parts.append(s3d.cut(door_frame, door_frame_cut))
    door_leaf = s3d.at(s3d.material(s3d.box("front_door_leaf", 760, 44, 1880), *WOOD), x=-580, y=110, z=120)
    knob = s3d.at(s3d.material(s3d.box("door_knob", 36, 36, 60), "brass", "#D8A84E"), x=-280, y=80, z=1060)
    parts.extend([door_leaf, knob])

    # Right-side mullioned upper window (z=1360..2160)
    win_frame = s3d.at(s3d.material(s3d.box("upper_window_frame", 960, 280, 840), *BURGUNDY), x=520, y=60, z=1360)
    win_cut = s3d.at(s3d.box("upper_window_cut", 840, 340, 720), x=520, y=60, z=1420)
    win_glass = s3d.at(s3d.material(s3d.box("upper_window_glass", 840, 20, 720), *GLASS), x=520, y=60, z=1420)
    mull_v = s3d.at(s3d.material(s3d.box("window_mullion_v", 44, 290, 720), *BURGUNDY), x=520, y=60, z=1420)
    mull_h = s3d.at(s3d.material(s3d.box("window_mullion_h", 840, 290, 44), *BURGUNDY), x=520, y=60, z=1760)
    parts.extend([win_frame, win_glass, mull_v, mull_h])

    # Projecting burgundy cornice band + tiled eave roof at z=2420..2600
    cornice = s3d.at(s3d.material(s3d.box("cornice_band", WIDTH, DEPTH, 80), *BURGUNDY), x=0, y=0, z=2420)
    eave_roof = s3d.at(s3d.material(s3d.box("tiled_eave_roof", WIDTH, DEPTH, 100), *TILE), x=0, y=0, z=2500)
    parts.extend([cornice, eave_roof])

    return s3d.assembly("shenmue_arcade_townhouse_facade", *parts)
