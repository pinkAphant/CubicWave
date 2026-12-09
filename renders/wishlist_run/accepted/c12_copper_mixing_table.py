"""Rust C12 copper skin mixing table seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) apothecary mixing table with mortar bowl, glass flasks, and reagent shelf. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#b87333")
OXIDE = ("copper", "#3a8e7e")
GLASS = ("glass", "#d8f0ec")
REAGENT = ("light", "#48e89a")
WOOD = ("oak", "#7a5430")

W, D, H = 1300, 700, 900


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *COPPER),
                                x=sx * (W / 2 - 60), y=sy * (D / 2 - 60), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", W - 120, D - 120, 30), *WOOD), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("tabletop", W, D, 50), *OXIDE), z=820))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("mortar_bowl", 220, 160, d2=280), *COPPER), x=-380, y=0, z=870))
        for i, fx in enumerate((120, 260, 400)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{i}", 90, 180), *GLASS), x=fx, y=80, z=870))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reagent_{i}", 70, 90), *REAGENT), x=fx, y=80, z=880))
    return s3d.assembly("c12_copper_mixing_table", *parts)
