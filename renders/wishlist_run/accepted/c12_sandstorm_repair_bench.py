"""Desert tan and matte olive heavy repair bench with anvil horn, tool rack, and vise."""
import sand3d as s3d

TAN = ("painted_metal", "#C8B08A")
OLIVE = ("painted_metal", "#555D42")
STEEL = ("brushed_steel", "#7F878E")
DARK = ("steel", "#363A3E")

WIDTH = 1400
DEPTH = 700
HEIGHT = 950


def build():
    parts = []
    # Four heavy steel legs at z=0..820
    for lx in (-620, 620):
        for ly in (-270, 270):
            parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{lx}_{ly}", 70, 70, 820), *DARK), x=lx, y=ly, z=0))

    # Lower olive shelf at z=220..260
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1240, 540, 40), *OLIVE), x=0, y=0, z=220))

    # Thick tan benchtop at z=820..880
    parts.append(s3d.at(s3d.material(s3d.box("benchtop", WIDTH, DEPTH, 60), *TAN), x=0, y=0, z=820))

    # Rear olive tool rack uprights + crossbar at z=880..1400
    for rx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{rx}", 50, 50, 520), *OLIVE), x=rx, y=290, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("rack_crossbar", 1240, 40, 50), *OLIVE), x=0, y=290, z=1350))

    # Forging anvil on left (x=-380) with horn reaching x=-700
    parts.append(s3d.at(s3d.material(s3d.box("anvil_base", 260, 200, 120), *DARK), x=-380, y=-40, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("anvil_waist", 160, 140, 80), *DARK), x=-380, y=-40, z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("anvil_face", 280, 180, 100), *DARK), x=-380, y=-40, z=1080))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("anvil_horn", 120, 180, d2=20), *DARK), x=-520, y=-40, z=1130, ry=-90))

    # Clamped vise on right (x=+420)
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 220, 220, 140), *OLIVE), x=420, y=-120, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw_fixed", 200, 60, 160), *STEEL), x=420, y=-200, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw_movable", 200, 60, 160), *STEEL), x=420, y=-40, z=1020))

    return s3d.assembly("c12_sandstorm_repair_bench", *parts)
