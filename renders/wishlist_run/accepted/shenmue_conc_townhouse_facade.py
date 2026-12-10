"""Postwar concrete and rust-red steel narrow townhouse facade."""
import sand3d as s3d

CONCRETE = ("concrete", "#9a9b97")
RUST = ("painted_metal", "#8f3d2e")
DARK = ("steel", "#2d3238")
GLASS = ("glass", "#7da8b8")
WOOD = ("oak", "#6e4a2e")

WIDTH = 2400
DEPTH = 900
HEIGHT = 2600


def build():
    parts = []
    # Main concrete wall with recessed doorway cutout
    wall_raw = s3d.at(s3d.box("townhouse_wall", WIDTH, 240, HEIGHT), y=120, z=0)
    door_cut = s3d.at(s3d.box("door_cut", 860, 400, 1960), x=-520, y=120, z=0)
    win_cut = s3d.at(s3d.box("win_cut", 1080, 400, 920), x=420, y=120, z=1420)
    wall = s3d.cut(wall_raw, door_cut, win_cut)
    s3d.material(wall, *CONCRETE)
    parts.append(wall)

    # Recessed doorway frame & door
    door_frame = s3d.at(s3d.box("door_frame", 920, 60, 2020), x=-520, y=20, z=0)
    door_panel = s3d.at(s3d.box("door_panel", 800, 40, 1900), x=-520, y=60, z=0)
    s3d.material(door_frame, *DARK)
    s3d.material(door_panel, *RUST)
    parts.extend([door_frame, door_panel])

    # Upper mullioned window
    win_glass = s3d.at(s3d.box("upper_window_glass", 1040, 20, 880), x=420, y=120, z=1440)
    win_mull_v = s3d.at(s3d.box("win_mull_v", 40, 40, 920), x=420, y=100, z=1420)
    win_mull_h = s3d.at(s3d.box("win_mull_h", 1080, 40, 40), x=420, y=100, z=1860)
    s3d.material(win_glass, *GLASS)
    s3d.material(win_mull_v, *DARK)
    s3d.material(win_mull_h, *DARK)
    parts.extend([win_glass, win_mull_v, win_mull_h])

    # Projecting rust-red steel eave roof & fascia
    eave = s3d.at(s3d.box("steel_eave_roof", WIDTH, DEPTH, 80), y=0, z=HEIGHT - 80)
    fascia = s3d.at(s3d.box("eave_fascia", WIDTH, 40, 140), y=-430, z=HEIGHT - 220)
    s3d.material(eave, *RUST)
    s3d.material(fascia, *RUST)
    parts.extend([eave, fascia])

    # Lower concrete plinth & side pilasters
    plinth = s3d.at(s3d.box("concrete_plinth", WIDTH, 280, 160), y=100, z=0)
    pil_l = s3d.at(s3d.box("pilaster_left", 160, 300, HEIGHT - 80), x=-1120, y=90, z=0)
    pil_r = s3d.at(s3d.box("pilaster_right", 160, 300, HEIGHT - 80), x=1120, y=90, z=0)
    s3d.material(plinth, *CONCRETE)
    s3d.material(pil_l, *CONCRETE)
    s3d.material(pil_r, *CONCRETE)
    parts.extend([plinth, pil_l, pil_r])

    return s3d.assembly("shenmue_conc_townhouse_facade", *parts)
