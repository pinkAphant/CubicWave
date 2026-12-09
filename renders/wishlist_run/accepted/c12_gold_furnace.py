"""Rust C12 gold skin furnace seated at z=0: gilded gold (#d4a843) and obsidian (#1c1d21) beehive smelting furnace with arched firebox, chimney flue, and stone base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GOLD = ("brass", "#d4a843")
OBSIDIAN = ("rock", "#1c1d21")
STONE = ("concrete", "#686a66")
EMBER = ("light", "#ff6b1a")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("furnace_plinth", 900, 120), *STONE))
        parts.append(s3d.at(s3d.material(s3d.dome("furnace_beehive", 820, 900), *GOLD), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_flue", 260, 430), *OBSIDIAN), z=1020))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flue_cap", 340, 60), *OBSIDIAN), z=1390))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_arch", 360, 180, 360), *OBSIDIAN), y=-370, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 260, 40, 220), *EMBER), y=-450, z=140))
    return s3d.assembly("c12_gold_furnace", *parts)
