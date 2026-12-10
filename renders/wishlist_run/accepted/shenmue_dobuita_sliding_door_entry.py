"""Weathered cedar and slate sliding entry door with threshold and noren awning."""
import sand3d as s3d

CEDAR = ("walnut", "#6E472B")
SLATE = ("rock", "#3B424C")
PAPER = ("fabric", "#E8E2D0")
BRASS = ("brass", "#C99A3B")
GLASS = ("glass", "#9AC4D8")


def build():
    parts = []
    # Slate threshold step at z=0..60
    threshold = s3d.at(s3d.material(s3d.box("slate_threshold_step", 450, 1600, 60), *SLATE), x=0, y=0, z=0)
    parts.append(threshold)

    # Left & right cedar door jambs (z=60..2150)
    for side, sx in [("left", -185), ("right", 185)]:
        jamb = s3d.at(s3d.material(s3d.box(f"cedar_jamb_{side}", 80, 120, 2090), *CEDAR), x=sx, y=-700, z=60)
        parts.append(jamb)

    # Top lintel beam
    lintel = s3d.at(s3d.material(s3d.box("cedar_lintel", 450, 160, 110), *CEDAR), x=0, y=-700, z=2040)
    parts.append(lintel)

    # Sliding wooden door panel with glass pane (offset in Y so it slides cleanly)
    door_frame = s3d.at(s3d.material(s3d.box("sliding_door_panel", 320, 44, 1960), *CEDAR), x=0, y=-620, z=60)
    door_glass = s3d.at(s3d.material(s3d.box("door_glass_pane", 220, 52, 780), *GLASS), x=0, y=-620, z=1120)
    door_handle = s3d.at(s3d.material(s3d.box("brass_door_pull", 36, 16, 160), *BRASS), x=-110, y=-592, z=960)
    parts.extend([door_frame, door_glass, door_handle])

    # Hanging noren awning curtain at top
    noren_bar = s3d.at(s3d.material(s3d.box("noren_awning_bar", 340, 20, 24), *CEDAR), x=0, y=-760, z=1960)
    parts.append(noren_bar)
    for i, cx in enumerate((-110, 0, 110)):
        flap = s3d.at(s3d.material(s3d.box(f"noren_flap_{i}", 96, 14, 260), *PAPER), x=cx, y=-760, z=1700)
        parts.append(flap)

    return s3d.assembly("shenmue_dobuita_sliding_door_entry", *parts)
