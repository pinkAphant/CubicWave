"""Rust C12 neon skin vending machine seated at z=0: matte black with glowing cyan and magenta trim armored vending machine with glass display front, keypad, and chute."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C22")
CYAN = ("light", "#00F0FF")
MAGENTA = ("light", "#FF2A85")
GLASS = ("glass", "#B8E8F0")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 520, 80), *BLACK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet", 800, 520, 1820), *BLACK), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("cyan_band", 812, 532, 60), *CYAN), z=160))
    parts.append(s3d.at(s3d.material(s3d.box("magenta_band", 812, 532, 60), *MAGENTA), z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 420, 20, 900), *GLASS), x=-120, y=-266, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 160, 30, 220), *STEEL), x=220, y=-265, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("chute", 400, 60, 200), *BLACK), x=-120, y=-270, z=200))
    return s3d.assembly("c12_neon_vending_machine", *parts)
