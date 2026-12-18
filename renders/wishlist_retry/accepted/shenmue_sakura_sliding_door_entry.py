"""Aged pine and mossy stone sliding entry door with glass panes and noren awning."""
import sand3d as s3d

PINE = ("pine", "#7C5836")
STONE = ("rock", "#5C6B57")
GLASS = ("glass", "#8BB8C8")
FABRIC = ("fabric", "#2E5244")
BRASS = ("brass", "#C89B42")

W, D, H = 1600, 450, 2150


def build():
    parts = []
    # Stone threshold step at z=0..60
    threshold = s3d.at(s3d.material(s3d.box("stone_threshold", W, D, 60), *STONE), x=0, y=0, z=0)
    parts.append(threshold)

    # Left & right stone pillars (x=±720, y=0, z=60..2020)
    for side, sx in [("left", -720), ("right", 720)]:
        pillar = s3d.at(s3d.material(s3d.box(f"stone_pillar_{side}", 160, 220, 1960), *STONE), x=sx, y=0, z=60)
        parts.append(pillar)

    # Top pine lintel beam (z=2020..2150)
    lintel = s3d.at(s3d.material(s3d.box("top_lintel_beam", W, 220, 130), *PINE), x=0, y=0, z=2020)
    parts.append(lintel)

    # Centered sliding door frame (1280 x 120 x 1960 at z=60..2020)
    frame_l = s3d.at(s3d.material(s3d.box("door_left_frame", 120, 120, 1960), *PINE), x=-580, y=0, z=60)
    frame_r = s3d.at(s3d.material(s3d.box("door_right_frame", 120, 120, 1960), *PINE), x=580, y=0, z=60)
    frame_b = s3d.at(s3d.material(s3d.box("door_bottom_rail", 1040, 120, 360), *PINE), x=0, y=0, z=60)
    frame_t = s3d.at(s3d.material(s3d.box("door_top_rail", 1040, 120, 140), *PINE), x=0, y=0, z=1880)
    parts.extend([frame_l, frame_r, frame_b, frame_t])

    # Glass pane in door
    glass = s3d.at(s3d.material(s3d.box("door_glass_pane", 1040, 24, 1380), *GLASS), x=0, y=0, z=420)
    parts.append(glass)

    # Hanging noren fabric awning under lintel
    for i, cx in enumerate([-330, 0, 330]):
        panel = s3d.at(s3d.material(s3d.box(f"noren_panel_{i}", 300, 20, 320), *FABRIC), x=cx, y=-68, z=1700)
        parts.append(panel)

    # Brass door handle
    handle = s3d.at(s3d.material(s3d.box("brass_handle", 40, 40, 120), *BRASS), x=580, y=-70, z=960)
    parts.append(handle)

    return s3d.assembly("shenmue_sakura_sliding_door_entry", *parts)
