"""Retro Melon-Smash upright arcade cabinet in crimson and rind-green painted metal with recessed CRT screen, glowing marquee, and hinged coin door."""
import sand3d as s3d

RIND_DARK = ("painted_metal", "#1F5E2E")
RIND_LIGHT = ("painted_metal", "#7BC45A")
FLESH_RED = ("painted_metal", "#E83B4E")
STEEL = ("steel", "#454A50")
BRASS = ("brass", "#D8A84E")
CHROME = ("chrome", "#C8CFD6")
SCREEN = ("glass", "#203028")
LIGHT = ("light", "#FFF0C8")


def build():
    parts = []
    plinth = s3d.at(s3d.material(s3d.box("cabinet_plinth", 640, 680, 80), *RIND_DARK), z=0)
    lower_body = s3d.at(s3d.material(s3d.box("lower_cabinet_body", 640, 640, 740), *FLESH_RED), y=20, z=80)
    parts.extend([plinth, lower_body])

    deck = s3d.at(s3d.material(s3d.box("control_deck", 660, 260, 76), *RIND_LIGHT), y=-150, z=820)
    joy_shaft = s3d.at(s3d.material(s3d.box("joystick_shaft", 18, 18, 52), *CHROME), x=-140, y=-180, z=896)
    joy_ball = s3d.at(s3d.material(s3d.box("joystick_ball", 38, 38, 38), *FLESH_RED), x=-140, y=-180, z=948)
    parts.extend([deck, joy_shaft, joy_ball])

    for i, bx in enumerate([40, 100, 160]):
        parts.append(s3d.at(s3d.material(s3d.box(f"arcade_button_{i}", 36, 36, 18), *BRASS), x=bx, y=-180, z=896))

    upper_outer = s3d.at(s3d.material(s3d.box("upper_screen_housing", 640, 520, 666), *FLESH_RED), y=80, z=890)
    screen_cut = s3d.at(s3d.box("screen_recess_cut", 520, 140, 440), y=-120, z=996)
    upper_body = s3d.cut(upper_outer, screen_cut)
    crt_screen = s3d.at(s3d.material(s3d.box("crt_screen", 500, 144, 420), *SCREEN), y=-114, z=1006)
    parts.extend([upper_body, crt_screen])

    marquee_box = s3d.at(s3d.material(s3d.box("marquee_header", 640, 260, 170), *RIND_DARK), y=-30, z=1556)
    marquee_glow = s3d.at(s3d.material(s3d.box("marquee_light_panel", 560, 20, 120), *LIGHT), y=-170, z=1580)
    parts.extend([marquee_box, marquee_glow])

    coin_door = s3d.at(s3d.material(s3d.box("coin_door_panel", 320, 24, 420), *STEEL), x=0, y=-312, z=220)
    coin_slot_l = s3d.at(s3d.material(s3d.box("coin_slot_left", 44, 16, 68), *BRASS), x=-64, y=-332, z=480)
    coin_slot_r = s3d.at(s3d.material(s3d.box("coin_slot_right", 44, 16, 68), *BRASS), x=64, y=-332, z=480)
    coin_group = s3d.group("coin_door_group", coin_door, coin_slot_l, coin_slot_r)
    s3d.joint("coin_door_hinge", coin_group, on=s3d.bbox(lower_body, "-Y-Z"), kind="revolute", axis="-Z", range=(0, 100))
    parts.append(coin_group)

    return s3d.assembly("wml_arcade_cabinet", *parts)
