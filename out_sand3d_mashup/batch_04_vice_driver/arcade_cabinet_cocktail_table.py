"""Retro 80s woodgrain cocktail tabletop arcade machine (860x620x740mm)."""
import sand3d as s3d

CAB = ("walnut", "#6B4226")
ACCENT = ("painted_metal", "#FF5DA2")
NEON = ("light", "#42F5C8")
BTN = ("glossy_plastic", "#FFD166")
SCREEN = ("glass", "#182A38")
STEEL = ("steel", "#23272E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Horizontal cocktail tabletop arcade with chrome legs and glass top
    parts.append(s3d.at(s3d.material(s3d.cylinder("leg_1", 40, 480), *CHROME), x=-340, y=-220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("leg_2", 40, 480), *CHROME), x=-340, y=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("leg_3", 40, 480), *CHROME), x=340, y=-220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("leg_4", 40, 480), *CHROME), x=340, y=220))
    parts.append(s3d.at(s3d.material(s3d.box("wood_body_5", 740, 520, 220), *CAB), z=460))
    parts.append(s3d.at(s3d.material(s3d.box("glass_top_6", 860, 620, 28), *SCREEN), z=680))
    parts.append(s3d.at(s3d.material(s3d.box("inner_screen_7", 420, 320, 20), *NEON), z=664))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_bar_8", 360, 80, 70), *ACCENT), y=-290, z=540))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stick_9", 14, 46), *CHROME), x=-80, y=-290, z=610))
    parts.append(s3d.at(s3d.material(s3d.sphere("knob_10", 32), *BTN), x=-80, y=-290, z=648))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_bar_11", 360, 80, 70), *ACCENT), y=290, z=540))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stick_12", 14, 46), *CHROME), x=-80, y=290, z=610))
    parts.append(s3d.at(s3d.material(s3d.sphere("knob_13", 32), *BTN), x=-80, y=290, z=648))
    return s3d.assembly("arcade_cabinet_cocktail_table", *parts)
