"""Vault-Tec blue-and-yellow recreation-room jukebox (860x660x1600mm)."""
import sand3d as s3d

WOOD = ("walnut", "#2B5282")
CHROME = ("chrome", "#D2D8DE")
NEON1 = ("light", "#F2C438")
NEON2 = ("light", "#4CE8FF")
GLASS = ("glass", "#E0F2F6")
DARK = ("steel", "#222428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 880, 680, 100), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 860, 660, 1240), *WOOD), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 550, 24, 520), *CHROME), y=-336, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_l", 64, 64, 1140), *NEON1), x=-398, y=-310, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pillar_r", 64, 64, 1140), *NEON1), x=398, y=-310, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("record_bay_glass", 584, 18, 360), *GLASS), y=-336, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("record_glow", 533, 14, 320), *NEON2), y=-306, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("button_bar", 619, 54, 72), *CHROME), y=-352, z=700))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crown_arch", 860, 620), *NEON2), y=310, z=1170, rx=90))
    return s3d.assembly("retro_jukebox_vault_rec", *parts)
