"""Rust C12 gold skin small wood box seated at z=0: gilded gold (#d4a843) and obsidian (#1c1d21) compact stash crate with hinged lid, padlock hasp, and slatted sides. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#D4A843")
OBSIDIAN = ("painted_metal", "#1C1D21")
STEEL = ("steel", "#363C42")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("crate_floor", 350, 380, 24), *OBSIDIAN))
    for sx in (-163, 163):
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_side_{sx}", 24, 380, 246), *GOLD), x=sx, z=24))
    for sy in (-178, 178):
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_end_{sy}", 302, 24, 246), *GOLD), y=sy, z=24))
    for sx in (-150, 150):
        for sy in (-165, 165):
            parts.append(s3d.at(s3d.material(s3d.box(f"corner_{sx}_{sy}", 34, 34, 290), *STEEL), x=sx, y=sy, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 350, 380, 28), *OBSIDIAN), z=270))
    parts.append(s3d.at(s3d.material(s3d.box("padlock_hasp", 48, 22, 70), *STEEL), y=-195, z=220))
    return s3d.assembly("c12_gold_small_wood_box", *parts)
