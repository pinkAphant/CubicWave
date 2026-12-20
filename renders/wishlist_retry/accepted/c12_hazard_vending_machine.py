"""Rust C12 hazmat skin vending machine seated at z=0: yellow and charcoal hazard-striped armored vending machine with glass display front, keypad, and chute."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E5B822")
CHARCOAL = ("painted_metal", "#2A2D34")
GLASS = ("glass", "#DFF2F6")
STEEL = ("brushed_steel", "#A7B0B8")
GLOW = ("light", "#FFD166")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("plinth", 800, 520, 80), *CHARCOAL))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 800, 480, 1820), *YELLOW), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("hazard_band_low", 816, 496, 120), *CHARCOAL), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("hazard_band_high", 816, 496, 120), *CHARCOAL), z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("display_window", 420, 24, 760), *GLASS), x=-110, y=-246, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_panel", 180, 30, 260), *CHARCOAL), x=220, y=-246, z=820))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 420, 60, 220), *STEEL), x=-110, y=-250, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow", 700, 30, 120), *GLOW), y=-246, z=1700))
    return s3d.assembly("c12_hazard_vending_machine", *parts)
