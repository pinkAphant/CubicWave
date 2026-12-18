"""Shenmue PS2-style harbor_tin double casement window with stone sill."""
import sand3d as s3d

TIN = ("brushed_steel", "#8C969E")
TEAL = ("painted_metal", "#3B7A75")
STONE = ("concrete", "#7A8088")
GLASS = ("glass", "#88B8D8")


def build():
    parts = []
    # Stone sill at z=0 (1300 x 300 x 60)
    sill = s3d.at(s3d.box("stone_sill", 1300, 300, 60), z=0)
    parts.append(s3d.material(sill, *STONE))

    # Teal wood outer frame (1240 x 120 x 1240 at z=60)
    frame_l = s3d.at(s3d.box("jamb_-1", 60, 120, 1240), x=-590, z=60)
    frame_r = s3d.at(s3d.box("jamb_1", 60, 120, 1240), x=590, z=60)
    frame_top = s3d.at(s3d.box("frame_top", 1240, 120, 60), z=1240)
    frame_bot = s3d.at(s3d.box("frame_bot", 1240, 120, 60), z=60)
    parts.extend([
        s3d.material(frame_l, *TEAL),
        s3d.material(frame_r, *TEAL),
        s3d.material(frame_top, *TEAL),
        s3d.material(frame_bot, *TEAL),
    ])

    # Galvanized tin shuttered side panels
    for sx in (-1, 1):
        shutter = s3d.at(s3d.box(f"shutter_{sx}", 140, 40, 1120), x=sx * 500, y=-80, z=120)
        parts.append(s3d.material(shutter, *TIN))

    # Twin casement glass panes with mullion
    mullion = s3d.at(s3d.box("center_mullion", 50, 60, 1120), z=120)
    parts.append(s3d.material(mullion, *TEAL))
    for sx in (-1, 1):
        pane = s3d.at(s3d.box(f"glass_pane_{sx}", 470, 16, 1120), x=sx * 265, z=120)
        parts.append(s3d.material(pane, *GLASS))

    return s3d.assembly("shenmue_harbor_double_casement_window", *parts)
