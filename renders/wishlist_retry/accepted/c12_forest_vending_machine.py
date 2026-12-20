"""Rust C12 forest skin vending machine seated at z=0: olive drab (#4b5d36) and dark oak (#5c3a21) armored vending machine with glass display front, keypad, and chute. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4B5D36")
DARK = ("painted_metal", "#293026")
OAK = ("oak", "#5C3A21")
GLASS = ("glass", "#B8D4DC")
SCREEN = ("light", "#FFB84D")
STEEL = ("brushed_steel", "#AEB5BC")
CHUTE = ("painted_metal", "#171A1C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 620, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet", 760, 560, 1720), *OLIVE), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("oak_trim", 780, 580, 80), *OAK), z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 420, 20, 620), *GLASS), x=-80, y=-290, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 120, 30, 180), *STEEL), x=240, y=-295, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("price_screen", 300, 20, 100), *SCREEN), x=-80, y=-290, z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("chute", 420, 40, 220), *CHUTE), x=-80, y=-290, z=220))
    return s3d.assembly("c12_forest_vending_machine", *parts)
