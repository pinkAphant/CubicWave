"""Rust C12 gold skin sheet metal door seated at z=0: gilded gold (#d4a843) and obsidian (#1c1d21) corrugated sheet metal door with welded cross-brace and lever handle. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#D4A843")
OBSIDIAN = ("painted_metal", "#1C1D21")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 100, 900, 40), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 100, 60, 1960), *STEEL), y=-420, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 100, 60, 1960), *STEEL), y=420, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 100, 900, 60), *STEEL), z=1940))
    parts.append(s3d.at(s3d.material(s3d.box("door_panel", 40, 780, 1900), *GOLD), z=40))
    for i, rz in enumerate((300, 750, 1200, 1650)):
        parts.append(s3d.at(s3d.material(s3d.box(f"corrugation_{i}", 20, 760, 80), *OBSIDIAN), x=-28, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace", 24, 760, 80), *OBSIDIAN), x=-30, z=950, ry=25))
    parts.append(s3d.at(s3d.material(s3d.box("lever_handle", 40, 140, 24), *STEEL), x=-40, y=-280, z=1000))
    return s3d.assembly("c12_gold_sheet_metal_door", *parts)
