"""Aged pine and mossy stone sliding entry door with noren awning."""
import sand3d as s3d

PINE = ("pine", "#7C5836")
STONE = ("rock", "#5C6B57")
GLASS = ("glass", "#93B8C9")
FABRIC = ("fabric", "#3B5E48")
IRON = ("steel", "#3A3E44")

WIDTH = 1600
DEPTH = 450
HEIGHT = 2150


def build():
    parts = []
    # Stone threshold step seated at z=0
    threshold = s3d.at(s3d.material(s3d.box("stone_threshold_step", WIDTH, DEPTH, 80), *STONE), z=0)
    parts.append(threshold)

    # Left & right stone/mossy piers
    pier_l = s3d.at(s3d.material(s3d.box("mossy_stone_pier_left", 180, 240, 2070), *STONE), x=-710, z=80)
    pier_r = s3d.at(s3d.material(s3d.box("mossy_stone_pier_right", 180, 240, 2070), *STONE), x=710, z=80)
    parts.extend([pier_l, pier_r])

    # Pine lintel beam & top header
    lintel = s3d.at(s3d.material(s3d.box("pine_lintel_beam", WIDTH, 260, 140), *PINE), z=1920)
    header = s3d.at(s3d.material(s3d.box("pine_top_header", WIDTH, 280, 90), *PINE), z=2060)
    parts.extend([lintel, header])

    # Sliding wooden door panels with glass panes
    for side, px in [("left", -305), ("right", 305)]:
        panel_frame = s3d.at(s3d.material(s3d.box(f"door_panel_frame_{side}", 610, 48, 1840), *PINE), x=px, z=80)
        glass_pane = s3d.at(s3d.material(s3d.box(f"door_glass_pane_{side}", 430, 20, 1120), *GLASS), x=px, y=-16, z=620)
        kick_plate = s3d.at(s3d.material(s3d.box(f"door_kick_plate_{side}", 530, 16, 260), *IRON), x=px, y=-28, z=120)
        parts.extend([panel_frame, glass_pane, kick_plate])

    # Hanging noren fabric awning under lintel
    for idx, nx in enumerate((-420, -140, 140, 420)):
        noren = s3d.at(s3d.material(s3d.box(f"noren_curtain_{idx}", 260, 16, 380), *FABRIC), x=nx, y=-136, z=1540)
        parts.append(noren)

    return s3d.assembly("shenmue_sakura_sliding_door_entry", *parts)
