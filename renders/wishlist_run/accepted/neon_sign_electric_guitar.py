"""Rock-bar steel neon guitar sign seated at z=0 (460x65x740 mm)."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
RED = ("light", "#FF3B30")
GOLD = ("light", "#FFE066")


def build():
    parts = []
    # Steel base plinth at z=0
    parts.append(s3d.material(s3d.box("sign_plinth", 220, 65, 40), *STEEL))
    # Double-cutaway guitar body outline (z=40..420)
    parts.append(s3d.at(s3d.material(s3d.box("guitar_body", 260, 24, 220), *RED), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("guitar_upper_bout", 200, 24, 160), *RED), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("guitar_cutaway", 90, 24, 120), *RED), x=95, z=260))
    # Gold fretboard neck + headstock (z=420..740)
    parts.append(s3d.at(s3d.material(s3d.box("guitar_neck", 60, 24, 240), *GOLD), z=420))
    parts.append(s3d.at(s3d.material(s3d.box("guitar_headstock", 110, 24, 80), *GOLD), z=660))
    return s3d.assembly("neon_sign_electric_guitar", *parts)
