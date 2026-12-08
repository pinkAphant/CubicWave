"""Tabletop mini UFO claw crane machine with joystick, glass panes, and 3-prong claw."""
import sand3d as s3d

PINK = ("painted_metal", "#FF4E8A")
ALU = ("aluminium", "#B2B8BE")
GLASS = ("glass", "#D8EEF4")
CHROME = ("chrome", "#CFD6DC")
DARK = ("painted_metal", "#22262C")
BUTTON = ("glossy_plastic", "#FFE45E")


def build():
    parts = []
    # Pink-trimmed base (520 x 480 x 220)
    base = s3d.at(s3d.material(s3d.box("crane_base", 520, 480, 220), *PINK), z=0)
    parts.append(base)

    # Joystick and drop button on top of base
    with s3d.facets(8):
        stick = s3d.at(s3d.material(s3d.cylinder("joystick_stick", 16, 48), *CHROME), x=-160, y=-160, z=220)
        ball = s3d.at(s3d.material(s3d.sphere("joystick_ball", 32), *DARK), x=-160, y=-160, z=260)
        btn = s3d.at(s3d.material(s3d.cylinder("drop_button", 36, 18), *BUTTON), x=160, y=-160, z=220)
        parts.extend([stick, ball, btn])

    # Four aluminium corner posts (z=220..820)
    for px in (-240, 240):
        for py in (-220, 220):
            post = s3d.at(s3d.material(s3d.box(f"corner_post_{px}_{py}", 40, 40, 600), *ALU), x=px, y=py, z=220)
            parts.append(post)

    # Glass panes (front, back, left, right)
    pane_front = s3d.at(s3d.material(s3d.box("glass_front", 440, 12, 560), *GLASS), x=0, y=-220, z=240)
    pane_back = s3d.at(s3d.material(s3d.box("glass_back", 440, 12, 560), *GLASS), x=0, y=220, z=240)
    pane_left = s3d.at(s3d.material(s3d.box("glass_left", 12, 400, 560), *GLASS), x=-240, y=0, z=240)
    pane_right = s3d.at(s3d.material(s3d.box("glass_right", 12, 400, 560), *GLASS), x=240, y=0, z=240)
    parts.extend([pane_front, pane_back, pane_left, pane_right])

    # Overhead X-Y gantry rail (z=820..920)
    top_frame = s3d.at(s3d.material(s3d.box("gantry_top_frame", 520, 480, 24), *ALU), x=0, y=0, z=820)
    rail_x = s3d.at(s3d.material(s3d.box("gantry_rail_x", 440, 24, 24), *ALU), x=0, y=0, z=860)
    rail_y = s3d.at(s3d.material(s3d.box("gantry_rail_y", 24, 400, 24), *ALU), x=0, y=0, z=880)
    parts.extend([top_frame, rail_x, rail_y])

    # 3-prong chrome claw hanging from gantry
    with s3d.facets(14):
        claw_cord = s3d.at(s3d.material(s3d.cylinder("claw_cord", 12, 120), *CHROME), x=0, y=0, z=740)
        claw_hub = s3d.at(s3d.material(s3d.cylinder("claw_hub", 48, 36), *CHROME), x=0, y=0, z=710)
        parts.extend([claw_cord, claw_hub])
        for cx, cy in ((-24, 0), (24, 0), (0, -24)):
            prong = s3d.at(s3d.material(s3d.box(f"claw_prong_{cx}_{cy}", 14, 14, 60), *CHROME), x=cx, y=cy, z=656)
            parts.append(prong)

    return s3d.assembly("arcade_mini_claw_crane", *parts)
