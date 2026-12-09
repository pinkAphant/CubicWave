"""Rust C12 rustbelt skin mixing table seated at z=0: flaking oxide (#8b3a2b) and galvanized steel (#9aa2a8) apothecary mixing table with mortar bowl, glass flasks, and reagent shelf. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OXIDE = ("painted_metal", "#8B3A2B")
GALV = ("brushed_steel", "#9AA2A8")
GLASS = ("glass", "#B8D8DC")
REAGENT = ("light", "#FFB84D")
BARK = ("bark", "#5A3E2B")

WIDTH = 1300
DEPTH = 700
HEIGHT = 1050


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{sx}_{sy}", 60, 60, 820), *GALV), x=sx * 600, y=sy * 300, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1200, 600, 40), *OXIDE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", WIDTH, DEPTH, 60), *OXIDE), z=820))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mortar_bowl", 220, 140), *GALV), x=-350, y=0, z=880))
        parts.append(s3d.at(s3d.material(s3d.cone("flask_1", 120, 220, d2=40), *GLASS), x=150, y=80, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reagent_glow", 80, 100), *REAGENT), x=150, y=80, z=900))
        parts.append(s3d.at(s3d.material(s3d.cone("flask_2", 100, 180, d2=30), *GLASS), x=320, y=-60, z=880))
    return s3d.assembly("c12_rustbelt_mixing_table", *parts)
