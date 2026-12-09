"""Tiki lounge glass neon pineapple sign seated on steel base with diamond body and crown."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D4EEF4")
AMBER = ("light", "#FFBA32")
GREEN = ("light", "#34E860")


def build():
    parts = []
    # Steel base plate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("steel_base", 420, 65, 24), *STEEL), z=0))

    # Glass backing panel (420 x 12 x 576 at y=+20, z=24..600)
    parts.append(s3d.at(s3d.material(s3d.box("glass_backing", 420, 12, 576), *GLASS), y=20, z=24))

    # Amber diamond pineapple body (420 x 24 x 320 at z=24..344)
    parts.append(s3d.at(s3d.material(s3d.box("pineapple_body", 420, 24, 320), *AMBER), y=-6, z=24))

    # Green crown leaves (420 x 24 x 256 at z=344..600)
    parts.append(s3d.at(s3d.material(s3d.box("pineapple_crown", 420, 24, 256), *GREEN), y=-6, z=344))

    return s3d.assembly("neon_sign_pineapple_tiki", *parts)
