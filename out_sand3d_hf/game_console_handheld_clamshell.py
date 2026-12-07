"""Foldable dual-screen clamshell portable game console with revolute screen_hinge."""
import sand3d as s3d

WIDTH = 148
DEPTH = 86
BASE_H = 22
LID_H = 18

COBALT = ("glossy_plastic", "#2A5EB8")
SCREEN = ("glass", "#1B232E")
RUBBER = ("rubber", "#23262A")
BTN_DARK = ("glossy_plastic", "#1E222A")


def build():
    parts = []
    # Lower control base (z = 0..22)
    lower_base = s3d.at(s3d.material(s3d.box("lower_base", WIDTH, DEPTH, BASE_H), *COBALT), z=0)
    parts.append(lower_base)

    # Inset lower touchscreen (z = 14..24)
    parts.append(s3d.at(s3d.material(s3d.box("lower_screen", 64, 48, 10), *SCREEN), y=-2, z=14))

    # Left D-pad (non-overlapping 3-piece cross, z = 16..26)
    parts.append(s3d.at(s3d.material(s3d.box("dpad_vert", 10, 26, 10), *RUBBER), x=-52, y=-2, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("dpad_left", 10, 10, 10), *RUBBER), x=-62, y=-2, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("dpad_right", 10, 10, 10), *RUBBER), x=-42, y=-2, z=16))

    # Right 4 face buttons (z = 16..26)
    with s3d.facets(6):
        for idx, (bx, by) in enumerate(((46, -2), (62, -2), (54, 10), (54, -14)), 1):
            btn = s3d.material(s3d.cylinder(f"face_btn_{idx}", 10, 10), *BTN_DARK)
            parts.append(s3d.at(btn, x=bx, y=by, z=16))

    # Hinged upper display clamshell lid (z = 26..44) with inset top screen
    lid_shell = s3d.at(s3d.material(s3d.box("upper_lid", WIDTH, DEPTH - 4, LID_H), *COBALT), y=2, z=26)
    top_screen = s3d.at(s3d.material(s3d.box("top_screen", 74, 52, 10), *SCREEN), y=2, z=24)
    lid_group = s3d.group("clamshell_lid", lid_shell, top_screen)
    parts.append(s3d.joint("screen_hinge", lid_group, on=s3d.bbox(lower_base, "+Y+Z"), kind="revolute", axis="X", range=(0, 155)))

    return s3d.assembly("game_console_handheld_clamshell", *parts)
