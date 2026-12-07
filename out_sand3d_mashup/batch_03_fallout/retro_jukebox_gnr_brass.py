"""Galaxy News Radio brass-trimmed tube-amp studio jukebox (900x680x1680mm)."""
import sand3d as s3d

WOOD = ("walnut", "#4A3424")
CHROME = ("chrome", "#D2D8DE")
NEON1 = ("light", "#E8B838")
NEON2 = ("light", "#FF6B3C")
GLASS = ("glass", "#E0F2F6")
DARK = ("steel", "#222428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 920, 700, 100), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 900, 680, 1320), *WOOD), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 576, 24, 520), *CHROME), y=-346, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_l", 64, 64, 1220), *NEON1), x=-418, y=-320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_r", 64, 64, 1220), *NEON1), x=418, y=-320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("record_bay_glass", 612, 18, 360), *GLASS), y=-346, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("record_glow", 558, 14, 320), *NEON2), y=-316, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("button_bar", 648, 54, 72), *CHROME), y=-362, z=700))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crown_arch", 900, 640), *NEON2), y=320, z=1230, rx=90))
    return s3d.assembly("retro_jukebox_gnr_brass", *parts)
