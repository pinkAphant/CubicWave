"""Classic 80s upright CRT arcade cabinet with hot-pink marquee (680x760x1780mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#1E2235")
ACCENT = ("painted_metal", "#FF3E9D")
NEON = ("light", "#22E8FF")
BTN = ("glossy_plastic", "#FFE45E")
SCREEN = ("glass", "#182A38")
STEEL = ("steel", "#23272E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Main cabinet body, recessed CRT screen, control deck, and marquee
    parts.append(s3d.at(s3d.material(s3d.box("base_box_1", 680, 680, 880), *CAB), y=40))
    parts.append(s3d.at(s3d.material(s3d.box("coin_door_2", 260, 24, 340), *STEEL), y=-308, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("coin_slot_3", 80, 30, 90), *BTN), y=-316, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("side_l_4", 34, 720, 920), *CAB), x=-323, y=20, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("side_r_5", 34, 720, 920), *CAB), x=323, y=20, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("back_panel_6", 612, 420, 920), *CAB), y=170, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("crt_bezel_7", 612, 40, 560), *STEEL), y=-100, z=980, rx=16))
    parts.append(s3d.at(s3d.material(s3d.box("crt_glass_8", 520, 28, 460), *SCREEN), y=-120, z=1020, rx=16))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_deck_9", 680, 300, 90), *ACCENT), y=-230, z=840, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stick_shaft_10", 16, 60), *CHROME), x=-140, y=-260, z=925))
    parts.append(s3d.at(s3d.material(s3d.sphere("stick_ball_11", 40), *BTN), x=-140, y=-260, z=975))
    parts.append(s3d.at(s3d.material(s3d.cylinder("btn_12", 30, 16), *BTN), x=-50, y=-255, z=925))
    parts.append(s3d.at(s3d.material(s3d.cylinder("btn_13", 30, 16), *BTN), x=-8, y=-255, z=925))
    parts.append(s3d.at(s3d.material(s3d.cylinder("btn_14", 30, 16), *BTN), x=34, y=-255, z=925))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_hood_15", 680, 280, 220), *CAB), y=-180, z=1540))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_light_16", 610, 22, 160), *NEON), y=-322, z=1570))
    return s3d.assembly("arcade_cabinet_upright_synth", *parts)
