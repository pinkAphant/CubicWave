"""Early-80s sloped-hood vector CRT arcade cabinet with trackball (660x780x1720mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#24303C")
ACCENT = ("painted_metal", "#39FF14")
NEON = ("light", "#00E5FF")
BTN = ("glossy_plastic", "#FFAA00")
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
    parts.append(s3d.at(s3d.material(s3d.sphere("trackball_10", 76), *CHROME), y=-260, z=905))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_hood_11", 680, 280, 220), *CAB), y=-180, z=1540))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_light_12", 610, 22, 160), *NEON), y=-322, z=1570))
    return s3d.assembly("arcade_cabinet_vector_sloped", *parts)
