"""Faded mustard stucco and burgundy projecting wooden bay window with planter and tiled mini-roof."""
import sand3d as s3d

STUCCO = ("concrete", "#D4A84F")
TRIM = ("painted_metal", "#7A2626")
GLASS = ("glass", "#88B8D8")
TERRA = ("ceramic", "#A64B38")
SOIL = ("soil", "#4A3424")
LEAF = ("leaf", "#3E7A3E")

WIDTH = 1400
DEPTH = 500
HEIGHT = 1350


def build():
    parts = []
    # Main stucco wall with cut window opening
    wall = s3d.at(s3d.box("bay_stucco_wall", WIDTH, DEPTH, HEIGHT), z=0)
    win_cut = s3d.at(s3d.box("bay_window_cut", 960, DEPTH + 40, 760), z=320)
    wall = s3d.cut(wall, win_cut)
    parts.append(s3d.material(wall, *STUCCO))

    # Projecting wooden bay window box (z=320..1080)
    bay_box = s3d.at(s3d.box("bay_window_box", 960, 260, 760), y=-320, z=320)
    bay_glass = s3d.at(s3d.box("bay_window_glass", 840, 20, 620), y=-440, z=390)
    parts.extend([s3d.material(bay_box, *TRIM), s3d.material(bay_glass, *GLASS)])

    # Window mullions
    for mx in (-280, 0, 280):
        mull = s3d.at(s3d.box(f"bay_mull_{mx}", 36, 24, 620), x=mx, y=-446, z=390)
        parts.append(s3d.material(mull, *TRIM))

    # Projecting sill planter box with soil and leafy shrubs
    planter = s3d.at(s3d.box("sill_planter_box", 920, 180, 180), y=-460, z=140)
    soil = s3d.at(s3d.box("sill_planter_soil", 860, 140, 40), y=-460, z=300)
    parts.extend([s3d.material(planter, *TRIM), s3d.material(soil, *SOIL)])
    with s3d.facets(8):
        for i, sx in enumerate((-280, 0, 280)):
            shrub = s3d.at(s3d.sphere(f"planter_shrub_{i}", 140), x=sx, y=-460, z=320)
            parts.append(s3d.material(shrub, *LEAF))

    # Sloped tiled mini-roof over bay window
    roof = s3d.at(s3d.box("bay_mini_roof", 1040, 340, 44), y=-320, z=1080)
    parts.append(s3d.material(roof, *TERRA))

    return s3d.assembly("shenmue_arcade_bay_window_unit", *parts)
