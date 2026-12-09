"""Illuminated DJ facade booth with dual CDJs and mixer."""
import sand3d as s3d

SCRIM = ("velvet", "#FAF7F2")
LIGHT = ("light", "#D946EF")
DARK = ("plastic", "#1E2226")
STEEL = ("steel", "#23272E")
CHROME = ("chrome", "#D0D7DE")

W, D, H = 1850, 740, 1220


def build():
    parts = []
    # 4-panel backlit scrim screen (z=0..1220)
    for i, px in enumerate((-690, -230, 230, 690)):
        parts.append(s3d.at(s3d.material(s3d.box(f"scrim_panel_{i}", 420, 40, H), *SCRIM), x=px, y=330, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("scrim_glow_bar", 1810, 24, 60), *LIGHT), y=330, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("scrim_glow_base", 1810, 24, 60), *LIGHT), y=330, z=0))
    for i, px in enumerate((-905, 905)):
        parts.append(s3d.at(s3d.material(s3d.box(f"scrim_post_{i}", 40, 60, H), *STEEL), x=px, y=330, z=0))

    # Folding table (top at z=900)
    parts.append(s3d.at(s3d.material(s3d.box("table_top", W, 520, 40), *DARK), y=-100, z=860))
    for i, (lx, ly) in enumerate(((-820, -320), (820, -320), (-820, 120), (820, 120))):
        parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{i}", 40, 40, 860), *STEEL), x=lx, y=ly, z=0))

    # Dual CDJ decks + 4-channel mixer
    for i, dx in enumerate((-560, 560)):
        parts.append(s3d.at(s3d.material(s3d.box(f"cdj_{i}", 420, 340, 60), *DARK), x=dx, y=-100, z=900))
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jog_{i}", 200, 24), *CHROME), x=dx, y=-100, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("mixer", 340, 340, 70), *DARK), y=-100, z=900))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"eq_knob_{i}", 30, 30, 30), *CHROME), x=-90 + i * 60, y=-180, z=970))

    return s3d.assembly("fest_dj_booth_scrim_facade", *parts)
