"""New Vegas neon-pillar magenta-and-gold casino jukebox (880x680x1720mm)."""
import sand3d as s3d

WOOD = ("walnut", "#4B225A")
CHROME = ("chrome", "#D2D8DE")
NEON1 = ("light", "#FF42A8")
NEON2 = ("light", "#FFD84A")
GLASS = ("glass", "#E0F2F6")
DARK = ("steel", "#222428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 900, 700, 100), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 880, 680, 1360), *WOOD), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 563, 24, 520), *CHROME), y=-346, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_l", 64, 64, 1260), *NEON1), x=-408, y=-320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_r", 64, 64, 1260), *NEON1), x=408, y=-320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("record_bay_glass", 598, 18, 360), *GLASS), y=-346, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("record_glow", 545, 14, 320), *NEON2), y=-316, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("button_bar", 633, 54, 72), *CHROME), y=-362, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("crown_step_1", 756, 625, 130), *WOOD), z=1460))
    parts.append(s3d.at(s3d.material(s3d.box("crown_step_2", 563, 557, 130), *NEON2), z=1590))
    return s3d.assembly("retro_jukebox_vegas_pillar", *parts)
