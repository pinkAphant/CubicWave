"""Wide 2-player versus fighter arcade cabinet with twin sticks (920x840x1820mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#2B1E4A")
ACCENT = ("painted_metal", "#FF5C35")
NEON = ("light", "#3CE8D4")
BTN = ("glossy_plastic", "#FFEE58")
SCREEN = ("glass", "#182A38")
STEEL = ("steel", "#23272E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Main cabinet body, recessed CRT screen, control deck, and marquee
    parts.append(s3d.at(s3d.material(s3d.box("base_box_1", 920, 680, 880), *CAB), y=40))
    parts.append(s3d.at(s3d.material(s3d.box("coin_door_2", 260, 24, 340), *STEEL), y=-308, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("coin_slot_3", 80, 30, 90), *BTN), y=-316, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("side_l_4", 34, 720, 980), *CAB), x=-443, y=20, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("side_r_5", 34, 720, 980), *CAB), x=443, y=20, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("back_panel_6", 852, 420, 980), *CAB), y=170, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("crt_bezel_7", 852, 40, 560), *STEEL), y=-100, z=980, rx=16))
    parts.append(s3d.at(s3d.material(s3d.box("crt_glass_8", 760, 28, 460), *SCREEN), y=-120, z=1020, rx=16))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_deck_9", 920, 300, 90), *ACCENT), y=-230, z=840, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stick_shaft_10", 16, 60), *CHROME), x=-220, y=-260, z=925))
    parts.append(s3d.at(s3d.material(s3d.sphere("stick_ball_11", 40), *BTN), x=-220, y=-260, z=975))
    parts.append(s3d.at(s3d.material(s3d.cylinder("btn_12", 30, 16), *BTN), x=-130, y=-255, z=925))
    parts.append(s3d.at(s3d.material(s3d.cylinder("btn_13", 30, 16), *BTN), x=-88, y=-255, z=925))
    parts.append(s3d.at(s3d.material(s3d.cylinder("btn_14", 30, 16), *BTN), x=-46, y=-255, z=925))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stick_shaft_15", 16, 60), *CHROME), x=140, y=-260, z=925))
    parts.append(s3d.at(s3d.material(s3d.sphere("stick_ball_16", 40), *BTN), x=140, y=-260, z=975))
    parts.append(s3d.at(s3d.material(s3d.cylinder("btn_17", 30, 16), *BTN), x=230, y=-255, z=925))
    parts.append(s3d.at(s3d.material(s3d.cylinder("btn_18", 30, 16), *BTN), x=272, y=-255, z=925))
    parts.append(s3d.at(s3d.material(s3d.cylinder("btn_19", 30, 16), *BTN), x=314, y=-255, z=925))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_hood_20", 920, 280, 220), *CAB), y=-180, z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_light_21", 850, 22, 160), *NEON), y=-322, z=1630))
    return s3d.assembly("arcade_cabinet_dual_fighter", *parts)
