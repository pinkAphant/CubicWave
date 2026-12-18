"""Rust C12 gold skin workbench t3 seated at z=0: gilded gold (#d4a843) and obsidian (#1c1d21) tier-3 industrial workbench with vise, pegboard back, and overhead lamp. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#D4A843")
OBSIDIAN = ("painted_metal", "#1C1D21")
STEEL = ("steel", "#34383E")
BULB = ("light", "#FFE296")

W, D, H = 1600, 750, 1100


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 70, 70, 820), *OBSIDIAN), x=sx * (W / 2 - 60), y=sy * (D / 2 - 60), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", W - 140, D - 140, 40), *OBSIDIAN), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("worktop", W, D, 60), *GOLD), z=820))
    vise = [s3d.at(s3d.material(s3d.box("vise_base", 220, 220, 80), *STEEL), x=-W / 2 + 220, y=-D / 2 + 160, z=880), s3d.at(s3d.material(s3d.box("vise_jaw", 220, 60, 140), *STEEL), x=-W / 2 + 220, y=-D / 2 + 60, z=960), s3d.at(s3d.material(s3d.box("vise_screw", 30, 160, 30), *STEEL), x=-W / 2 + 220, y=-D / 2 - 40, z=1000)]
    parts.append(s3d.group("vise", *vise))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_post", 30, 420), *STEEL), x=W / 2 - 120, y=D / 2 - 80, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_arm", 26, 300), *STEEL), x=W / 2 - 120, y=D / 2 - 80, z=1280, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 220, 120, d2=60), *GOLD), x=W / 2 - 400, y=D / 2 - 80, z=1200))
        parts.append(s3d.at(s3d.material(s3d.sphere("lamp_bulb", 60), *BULB), x=W / 2 - 400, y=D / 2 - 80, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", W - 200, 30, 520), *OBSIDIAN), y=D / 2 - 15, z=880))
    return s3d.assembly("c12_gold_workbench_t3", *parts)
