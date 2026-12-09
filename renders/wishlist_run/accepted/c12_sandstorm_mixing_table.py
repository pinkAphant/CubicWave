"""Rust C12 sandstorm skin mixing table seated at z=0: desert tan (#c8b08a) and matte olive (#555d42) apothecary mixing table with mortar bowl, glass flasks, and reagent shelf. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAN = ("birch", "#c8b08a")
OLIVE = ("painted_metal", "#555d42")
STEEL = ("brushed_steel", "#a8abb0")
GLASS = ("glass", "#d8ecee")
CHEM = ("plastic", "#d4a238")
CERAMIC = ("ceramic", "#b8a890")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 50, 50, 820), *OLIVE), x=sx * 310, y=sy * 460, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 620, 920, 30), *TAN), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("worktop", 700, 1050, 50), *TAN), z=820))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mortar", 180, 140), *CERAMIC), x=-180, y=-220, z=870))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flask_1", 120, 220), *GLASS), x=180, y=180, z=870))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reagent_1", 100, 160), *CHEM), x=180, y=180, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flask_2", 100, 180), *GLASS), x=120, y=-120, z=870))
    return s3d.assembly("c12_sandstorm_mixing_table", *parts)
