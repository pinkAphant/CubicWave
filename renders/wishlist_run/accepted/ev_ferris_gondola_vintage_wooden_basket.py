"""Vintage wooden basket ferris gondola with forged hanger rods and side gate."""
import sand3d as s3d

BIRCH = ("birch", "#C8A068")
STEEL = ("steel", "#3C4248")
BRASS = ("brass", "#D4A446")

W, D, H = 1350, 1200, 1780


def build():
    parts = []
    # Forged steel hanger rods rising from basket floor to top suspension yoke at z=1780
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"hanger_rod_{sx}_{sy}", 36, 36, 1520), *STEEL), x=sx * 560, y=sy * 420, z=220))

    # Top suspension cross-yoke at z=1740..1780
    parts.append(s3d.at(s3d.material(s3d.box("top_yoke_f", 1160, 44, 40), *STEEL), y=-420, z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("top_yoke_b", 1160, 44, 40), *STEEL), y=420, z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("top_yoke_l", 44, 880, 40), *STEEL), x=-560, z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("top_yoke_r", 44, 880, 40), *STEEL), x=560, z=1740))

    # Flared woven birch basket car (z=220..1120)
    parts.append(s3d.at(s3d.material(s3d.box("basket_floor", 1160, 880, 60), *BIRCH), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("basket_front", 1160, 44, 840), *BIRCH), y=-420, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("basket_back", 1160, 44, 840), *BIRCH), y=420, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("basket_left", 44, 880, 840), *BIRCH), x=-560, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("basket_right", 44, 880, 840), *BIRCH), x=560, z=280))

    # Brass corner trim bands
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"brass_corner_{sx}_{sy}", 56, 56, 860), *BRASS), x=sx * 560, y=sy * 420, z=270))

    # Side entry gate on +X side
    parts.append(s3d.at(s3d.material(s3d.box("entry_gate_panel", 36, 520, 760), *BIRCH), x=586, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("entry_gate_latch", 44, 80, 44), *BRASS), x=604, z=680))

    return s3d.assembly("ev_ferris_gondola_vintage_wooden_basket", *parts)
