"""Rust C12 scrap skin vending machine seated at z=0: rusted sheet-metal (#7a4326) and welded rebar (#3d3f42) armored vending machine with glass display front, keypad, and chute."""
import sand3d as s3d

RUST = ("steel", "#7a4326")
REBAR = ("steel", "#3d3f42")
GLASS = ("glass", "#9fd4e8")
GLOW = ("light", "#ff9a3c")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 600, 80), *REBAR), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet", 800, 600, 1820), *RUST), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 560, 20, 900), *GLASS), x=-60, y=-306, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 140, 30, 200), *REBAR), x=280, y=-310, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("chute", 500, 40, 200), *REBAR), x=0, y=-310, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow", 700, 30, 120), *GLOW), y=-305, z=1650))
    return s3d.assembly("c12_scrap_vending_machine", *parts)
