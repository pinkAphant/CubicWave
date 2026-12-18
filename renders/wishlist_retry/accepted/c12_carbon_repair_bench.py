"""Woven carbon and anodized red heavy repair bench with anvil horn, tool rack, and vise."""
import sand3d as s3d

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
STEEL = ("brushed_steel", "#AEB5BC")
DARK = ("steel", "#2A2E34")

W, D, H = 1400, 700, 900


def build():
    parts = []
    # Four heavy steel legs seated at z=0
    for lx in (-620, 620):
        for ly in (-270, 270):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 60, 60, 820), *DARK), x=lx, y=ly, z=0))

    # Lower carbon shelf
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1240, 540, 36), *CARBON), z=220))

    # Thick anodized red benchtop at z=820..900
    parts.append(s3d.at(s3d.material(s3d.box("benchtop", W, D, 80), *RED), z=820))

    # Rear tool rack uprights + crossbar
    for rx in (-580, 580):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{rx}", 44, 44, 420), *DARK), x=rx, y=280, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("rack_bar", 1200, 40, 40), *CARBON), y=280, z=1260))

    # Forging anvil horn on left
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("anvil_base", 260, 180, 120), *DARK), x=-420, y=-40, z=900))
        parts.append(s3d.at(s3d.material(s3d.box("anvil_face", 220, 150, 110), *STEEL), x=-420, y=-40, z=1020))
        parts.append(s3d.at(s3d.material(s3d.wedge("anvil_horn", 220, 120, 90), *STEEL), x=-180, y=-40, z=1020))

    # Clamped vise on right
    parts.append(s3d.at(s3d.material(s3d.box("vise_body", 220, 220, 160), *DARK), x=480, y=-120, z=900))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_screw", 36, 140), *STEEL), x=480, y=-230, z=980, rx=90))

    return s3d.assembly("c12_carbon_repair_bench", *parts)
