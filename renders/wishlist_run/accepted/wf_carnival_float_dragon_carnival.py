"""Glowing neon dragon carnival float seated at z=0 (2950x1250x2350mm)."""
import sand3d as s3d

PINK = ("painted_metal", "#E0287A")
CYAN = ("light", "#00F0FF")
GOLD = ("painted_metal", "#FFCC33")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    with s3d.facets(12):
        # 4 chunky carnival wheels
        for wx in (-950, 950):
            for wy in (-560, 560):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 340, 90), *DARK), x=wx, y=wy - 45, z=170, rx=90))
        # Articulated segmented body
        parts.append(s3d.at(s3d.material(s3d.box("float_chassis", 2600, 1050, 220), *PINK), z=220))
        for i, sx in enumerate((-850, -300, 250, 800)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"body_seg_{i}", 620), *PINK), x=sx, z=440))
        # Backlit spine fins
        for i, sx in enumerate((-850, -300, 250, 800)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"spine_fin_{i}", 220, 420, d2=40), *CYAN), x=sx, z=920))
        # Long neck + head reaching z=2350
        parts.append(s3d.at(s3d.material(s3d.box("dragon_neck", 320, 320, 900), *PINK), x=1150, z=700, ry=-20))
        parts.append(s3d.at(s3d.material(s3d.box("dragon_head", 520, 380, 360), *PINK), x=1350, z=1550))
        parts.append(s3d.at(s3d.material(s3d.box("dragon_jaw", 420, 300, 140), *GOLD), x=1420, z=1480))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_l", 120, 320, d2=20), *GOLD), x=1250, y=120, z=1880, ry=-25))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_r", 120, 320, d2=20), *GOLD), x=1250, y=-120, z=1880, ry=-25))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_l", 90), *CYAN), x=1560, y=140, z=1720))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_r", 90), *CYAN), x=1560, y=-140, z=1720))
        # Tail curling behind
        parts.append(s3d.at(s3d.material(s3d.cone("tail_spike", 300, 700, d2=30), *CYAN), x=-1450, z=600, ry=75))
    return s3d.assembly("wf_carnival_float_dragon_carnival", *parts)
