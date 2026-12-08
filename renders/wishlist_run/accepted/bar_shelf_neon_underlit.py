"""Wall-bracket floating bar shelf with glass deck and neon underside strip."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
GLASS = ("glass", "#D4EEF4")
NEON = ("light", "#48E8FF")


def build():
    parts = []
    # Two wall brackets seated at z=0
    for side, bx in (("left", -540), ("right", 540)):
        parts.append(s3d.at(s3d.material(s3d.box(f"wall_bracket_{side}", 40, 240, 120), *STEEL), x=bx, z=0))
    # Glass top deck (1220 x 280 x 20)
    parts.append(s3d.at(s3d.material(s3d.box("glass_deck", 1220, 280, 20), *GLASS), z=120))
    # Neon underside strip (1140 x 200 x 20)
    parts.append(s3d.at(s3d.material(s3d.box("neon_understrip", 1140, 200, 20), *NEON), z=100))
    return s3d.assembly("bar_shelf_neon_underlit", *parts)
