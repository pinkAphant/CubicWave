"""Nuka-World red-enamel neon-dome arcade jukebox (840x640x1640mm)."""
import sand3d as s3d

WOOD = ("walnut", "#B82824")
CHROME = ("chrome", "#D2D8DE")
NEON1 = ("light", "#FFE45E")
NEON2 = ("light", "#FF428E")
GLASS = ("glass", "#E0F2F6")
DARK = ("steel", "#222428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 860, 660, 100), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 840, 640, 1280), *WOOD), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 537, 24, 520), *CHROME), y=-326, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_l", 64, 64, 1180), *NEON1), x=-388, y=-300, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_r", 64, 64, 1180), *NEON1), x=388, y=-300, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("record_bay_glass", 571, 18, 360), *GLASS), y=-326, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("record_glow", 520, 14, 320), *NEON2), y=-296, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("button_bar", 604, 54, 72), *CHROME), y=-342, z=700))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("neon_crown_dome", 640, 260), *NEON2), z=1380))
    return s3d.assembly("retro_jukebox_nuka_dome", *parts)
