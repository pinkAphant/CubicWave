"""Art-Deco stepped-cathedral speaker cabinet jukebox (880x660x1740mm)."""
import sand3d as s3d

WOOD = ("walnut", "#5A3826")
CHROME = ("chrome", "#D2D8DE")
NEON1 = ("light", "#F0B842")
NEON2 = ("light", "#FF7042")
GLASS = ("glass", "#E0F2F6")
DARK = ("steel", "#222428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 900, 680, 100), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 880, 660, 1380), *WOOD), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 563, 24, 520), *CHROME), y=-336, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_l", 64, 64, 1280), *NEON1), x=-408, y=-310, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_r", 64, 64, 1280), *NEON1), x=408, y=-310, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("record_bay_glass", 598, 18, 360), *GLASS), y=-336, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("record_glow", 545, 14, 320), *NEON2), y=-306, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("button_bar", 633, 54, 72), *CHROME), y=-352, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("crown_step_1", 756, 607, 130), *WOOD), z=1480))
    parts.append(s3d.at(s3d.material(s3d.box("crown_step_2", 563, 541, 130), *NEON2), z=1610))
    return s3d.assembly("retro_jukebox_cathedral_deco", *parts)
