"""Rust C12 gold skin workbench t3 seated at z=0: gilded gold (#d4a843) and obsidian (#1c1d21) tier-3 industrial workbench with vise, pegboard back, and overhead lamp. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#D4A843")
OBSIDIAN = ("painted_metal", "#1C1D21")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFE296")


def build():
    parts = []
    for sx in (-725, 725):
        for sy in (-225, 225):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 50, 50, 860), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1450, 450, 30), *OBSIDIAN), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1500, 500, 50), *GOLD), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 180, 120), *STEEL), x=-560, y=-290, z=910))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 40, 100), *OBSIDIAN), x=-560, y=-390, z=930))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 1400, 30, 600), *OBSIDIAN), y=235, z=910))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_post", 30, 30, 420), *STEEL), x=620, y=200, z=910))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 30, 220, 30), *STEEL), x=620, y=100, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_shade", 160, 160, 60), *LAMP), x=620, y=0, z=1260))
    return s3d.assembly("c12_gold_workbench_t3", *parts)
