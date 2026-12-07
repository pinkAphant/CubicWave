"""Atomic starburst twin-fin turquoise lounge jukebox (920x680x1700mm)."""
import sand3d as s3d

WOOD = ("walnut", "#247C82")
CHROME = ("chrome", "#D2D8DE")
NEON1 = ("light", "#FF5C8A")
NEON2 = ("light", "#FFE45C")
GLASS = ("glass", "#E0F2F6")
DARK = ("steel", "#222428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 940, 700, 100), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 920, 680, 1340), *WOOD), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 588, 24, 520), *CHROME), y=-346, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_l", 64, 64, 1240), *NEON1), x=-428, y=-320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_r", 64, 64, 1240), *NEON1), x=428, y=-320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("record_bay_glass", 625, 18, 360), *GLASS), y=-346, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("record_glow", 570, 14, 320), *NEON2), y=-316, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("button_bar", 662, 54, 72), *CHROME), y=-362, z=700))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("neon_crown_dome", 680, 260), *NEON2), z=1440))
    return s3d.assembly("retro_jukebox_starburst_atomic", *parts)
