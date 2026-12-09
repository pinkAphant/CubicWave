"""Mobile lead-glass radiation barrier shield with H-frame and casters."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
LEAD_PANEL = ("painted_metal", "#8C9298")
LEAD_GLASS = ("glass", "#A8C8B8")

WIDTH = 1050
DEPTH = 520
HEIGHT = 1850


def build():
    parts = []
    # 4 caster wheels (d=100, z=0..100)
    with s3d.facets(8):
        for wx in (-440, 440):
            for wy in (-200, 200):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 100, 60), *STEEL), x=wx, y=wy, z=0))

    # H-frame uprights (z=100..1850)
    for sx in (-485, 485):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 80, 80, 1750), *STEEL), x=sx, y=0, z=100))

    # Lower lead-lined steel apron (z=100..920)
    parts.append(s3d.at(s3d.material(s3d.box("lead_apron", 890, 40, 820), *LEAD_PANEL), x=0, y=0, z=100))

    # Upper thick leaded viewing window (z=920..1850)
    parts.append(s3d.at(s3d.material(s3d.box("lead_glass_window", 890, 24, 930), *LEAD_GLASS), x=0, y=0, z=920))
    # Window cross mullions
    parts.append(s3d.at(s3d.material(s3d.box("mullion_v", 40, 44, 930), *STEEL), x=0, y=0, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("mullion_h", 890, 44, 40), *STEEL), x=0, y=0, z=1380))

    return s3d.assembly("hazmat_radiation_shield_screen", *parts)
