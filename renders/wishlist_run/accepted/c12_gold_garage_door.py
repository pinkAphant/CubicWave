"""Rust C12 gold skin garage door seated at z=0: gilded gold (#d4a843) and obsidian (#1c1d21) sectional roll-up garage door with horizontal ribs and side tracks. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#D4A843")
OBSIDIAN = ("painted_metal", "#1C1D21")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"track_{sx}", 180, 180, 2400), x=sx * 1010, z=0), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("header", 2200, 180, 180), z=2220), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("door_panel", 1840, 60, 2220), z=0), *GOLD))
    for i in range(5):
        parts.append(s3d.material(s3d.at(s3d.box(f"rib_{i}", 1840, 20, 60), y=-40, z=200 + i * 420), *OBSIDIAN))
    return s3d.assembly("c12_gold_garage_door", *parts)
