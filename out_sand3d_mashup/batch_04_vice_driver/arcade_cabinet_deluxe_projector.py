"""Deluxe big-screen rear-projection arcade showcase cabinet (1040x1100x2080mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#20242C")
ACCENT = ("painted_metal", "#FF6B35")
NEON = ("light", "#38E8FF")
BTN = ("glossy_plastic", "#FFD166")
SCREEN = ("glass", "#182A38")
STEEL = ("steel", "#23272E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Deluxe rear-projection big-screen arcade showcase
    parts.append(s3d.at(s3d.material(s3d.box("rear_cabinet_1", 1040, 740, 1900), *CAB), y=180))
    parts.append(s3d.at(s3d.material(s3d.box("big_screen_2", 920, 32, 740), *SCREEN), y=-198, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("control_pedestal_3", 960, 380, 860), *ACCENT), y=-360))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stick_4", 18, 62), *CHROME), x=-260, y=-390, z=860))
    parts.append(s3d.at(s3d.material(s3d.sphere("ball_5", 44), *BTN), x=-260, y=-390, z=912))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stick_6", 18, 62), *CHROME), x=220, y=-390, z=860))
    parts.append(s3d.at(s3d.material(s3d.sphere("ball_7", 44), *BTN), x=220, y=-390, z=912))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_crown_8", 1040, 360, 220), *NEON), y=20, z=1860))
    return s3d.assembly("arcade_cabinet_deluxe_projector", *parts)
