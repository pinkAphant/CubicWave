"""Rhythm music arcade cabinet with twin speaker towers and stage pad (1100x1180x2040mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#22243A")
ACCENT = ("painted_metal", "#FF33CC")
NEON = ("light", "#00E5FF")
BTN = ("glossy_plastic", "#FFE600")
SCREEN = ("glass", "#182A38")
STEEL = ("steel", "#23272E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Rhythm arcade machine with floor dance pad and twin speaker columns
    parts.append(s3d.at(s3d.material(s3d.box("stage_pad_1", 960, 620, 65), *STEEL), y=-260))
    parts.append(s3d.at(s3d.material(s3d.box("arrow_tile_2", 180, 180, 18), *NEON), x=-220, y=-260, z=65))
    parts.append(s3d.at(s3d.material(s3d.box("arrow_tile_3", 180, 180, 18), *NEON), x=220, y=-260, z=65))
    parts.append(s3d.at(s3d.material(s3d.box("arrow_tile_4", 180, 180, 18), *NEON), y=-440, z=65))
    parts.append(s3d.at(s3d.material(s3d.box("arrow_tile_5", 180, 180, 18), *NEON), y=-80, z=65))
    parts.append(s3d.at(s3d.material(s3d.box("main_cab_6", 740, 520, 1800), *CAB), y=300))
    parts.append(s3d.at(s3d.material(s3d.box("screen_7", 620, 30, 520), *SCREEN), y=32, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("spk_tower_8", 180, 420, 1880), *ACCENT), x=-460, y=280))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_9", 140, 30), *STEEL), x=-460, y=64, z=480, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("mid_10", 120, 30), *NEON), x=-460, y=64, z=1460, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("spk_tower_11", 180, 420, 1880), *ACCENT), x=460, y=280))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_12", 140, 30), *STEEL), x=460, y=64, z=480, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("mid_13", 120, 30), *NEON), x=460, y=64, z=1460, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("header_arch_14", 1100, 360, 220), *NEON), y=240, z=1820))
    return s3d.assembly("arcade_cabinet_rhythm_tower", *parts)
