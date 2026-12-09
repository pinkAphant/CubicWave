"""Rust C12 carbon skin mixing table seated at z=0: woven carbon fiber (#1e2024) and anodized red (#d92b2b) apothecary mixing table with mortar bowl, glass flasks, and reagent shelf. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
STEEL = ("brushed_steel", "#B8C2CC")
GLASS = ("glass", "#D8EEF2")
CHEM = ("light", "#FF4B4B")
CERAMIC = ("ceramic", "#E8E2D0")

W, D, H = 700, 1050, 1300


def build():
    parts = []
    # Four corner legs + lower shelf frame
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 860), *CARBON), x=sx * 300, y=sy * 475, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 620, 970, 32), *CARBON), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("main_top", W, D, 56), *CARBON), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("backsplash", W, 36, 380), *RED), y=495, z=916))

    # Central mortar bowl + pestle
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mortar_bowl", 220, 140), *CERAMIC), x=-120, y=-120, z=916))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pestle", 42, 220), *STEEL), x=-120, y=-120, z=980, ry=25))

        # Three glass reagent flasks on rear shelf
        for i, fx in enumerate((-200, 0, 200)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{i}", 90, 180), *GLASS), x=fx, y=320, z=916))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reagent_{i}", 70, 90), *CHEM), x=fx, y=320, z=926))

    return s3d.assembly("c12_carbon_mixing_table", *parts)
