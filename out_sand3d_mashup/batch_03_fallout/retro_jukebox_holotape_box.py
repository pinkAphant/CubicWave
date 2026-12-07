"""Coin-op industrial holotape music playback jukebox (820x620x1560mm)."""
import sand3d as s3d

WOOD = ("walnut", "#4E564C")
CHROME = ("chrome", "#D2D8DE")
NEON1 = ("light", "#4BFF78")
NEON2 = ("light", "#FFB838")
GLASS = ("glass", "#E0F2F6")
DARK = ("steel", "#222428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 840, 640, 100), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 820, 620, 1200), *WOOD), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 524, 24, 520), *CHROME), y=-316, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_l", 64, 64, 1100), *NEON1), x=-378, y=-290, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_r", 64, 64, 1100), *NEON1), x=378, y=-290, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("record_bay_glass", 557, 18, 360), *GLASS), y=-316, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("record_glow", 508, 14, 320), *NEON2), y=-286, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("button_bar", 590, 54, 72), *CHROME), y=-332, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("crown_step_1", 705, 570, 130), *WOOD), z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("crown_step_2", 524, 508, 130), *NEON2), z=1430))
    return s3d.assembly("retro_jukebox_holotape_box", *parts)
