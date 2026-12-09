"""Frost white and ice blue armored vending machine."""
import sand3d as s3d

WHITE = ("painted_metal", "#DCE4EC")
BLUE = ("painted_metal", "#5FA8D3")
GLASS = ("glass", "#D8EEF5")
DARK = ("steel", "#23282D")
LIGHT = ("light", "#8EE6FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 520, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_body", 800, 520, 1820), *WHITE), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 820, 540, 60), *BLUE), z=1840))
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 420, 24, 920), *GLASS), x=-100, y=-270, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 160, 30, 240), *DARK), x=220, y=-270, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("chute", 420, 40, 220), *BLUE), x=-100, y=-270, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("header_light", 680, 30, 120), *LIGHT), y=-270, z=1680))
    return s3d.assembly("c12_arctic_vending_machine", *parts)
