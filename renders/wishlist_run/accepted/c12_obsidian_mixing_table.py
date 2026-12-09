"""Rust C12 obsidian skin mixing table seated at z=0: volcanic obsidian (#16161a) and molten orange (#ff5a1f) apothecary mixing table with mortar bowl, glass flasks, and reagent shelf. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OBSIDIAN = ("rock", "#16161A")
MOLTEN = ("light", "#FF5A1F")
GLASS = ("glass", "#D8F0F2")
REAGENT = ("water", "#FF7A2F")
BRASS = ("brass", "#C99A3E")

W, D, H = 700, 1050, 900


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *OBSIDIAN),
                                    x=sx * (W / 2 - 45), y=sy * (D / 2 - 45), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", W - 120, D - 120, 30), *OBSIDIAN), z=220))
        parts.append(s3d.at(s3d.material(s3d.box("tabletop", W, D, 50), *OBSIDIAN), z=820))
        parts.append(s3d.at(s3d.material(s3d.box("molten_inlay", W - 80, D - 80, 12), *MOLTEN), z=868))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mortar_bowl", 180, 120), *OBSIDIAN), x=-120, y=-200, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reagent_pool", 140, 20), *REAGENT), x=-120, y=-200, z=980))
        for i, fx in enumerate((80, 160, 240)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{i}", 70, 140), *GLASS), x=fx, y=180, z=880))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reagent_{i}", 50, 60), *REAGENT), x=fx, y=180, z=890))
    return s3d.assembly("c12_obsidian_mixing_table", *parts)
