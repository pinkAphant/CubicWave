"""Rust C12 gold skin locker seated at z=0: gilded gold (#d4a843) and obsidian (#1c1d21) triple-bay metal gear locker with louvered vents and padlock clasps. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#D4A843")
OBSIDIAN = ("painted_metal", "#1C1D21")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 500, 1100, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_body", 480, 1080, 1870), *GOLD), x=0, z=80))
    for i in range(3):
        dz = 80 + i * 620
        parts.append(s3d.at(s3d.material(s3d.box(f"door_{i}", 20, 1000, 580), *OBSIDIAN), x=-246, z=dz + 20))
        for j in range(4):
            parts.append(s3d.at(s3d.material(s3d.box(f"vent_{i}_{j}", 14, 420, 24), *STEEL), x=-252, y=-100, z=dz + 380 + j * 48))
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_{i}", 28, 36, 120), *STEEL), x=-262, y=360, z=dz + 260))
    return s3d.assembly("c12_gold_locker", *parts)
