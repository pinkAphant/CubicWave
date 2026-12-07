"""Weathered wasteland barroom vacuum-tube jukebox (840x640x1580mm)."""
import sand3d as s3d

WOOD = ("walnut", "#5C4234")
CHROME = ("chrome", "#D2D8DE")
NEON1 = ("light", "#D88E38")
NEON2 = ("light", "#9AE866")
GLASS = ("glass", "#E0F2F6")
DARK = ("steel", "#222428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 860, 660, 100), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 840, 640, 1220), *WOOD), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 537, 24, 520), *CHROME), y=-326, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_l", 64, 64, 1120), *NEON1), x=-388, y=-300, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_r", 64, 64, 1120), *NEON1), x=388, y=-300, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("record_bay_glass", 571, 18, 360), *GLASS), y=-326, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("record_glow", 520, 14, 320), *NEON2), y=-296, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("button_bar", 604, 54, 72), *CHROME), y=-342, z=700))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crown_arch", 840, 600), *NEON2), y=300, z=1160, rx=90))
    return s3d.assembly("retro_jukebox_rusted_bar", *parts)
