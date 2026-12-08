"""Carved stone courtyard ofrenda with marigold-petal cross inlay and bronze sconces."""
import sand3d as s3d

WIDTH = 1500
DEPTH = 820
HEIGHT = 1380

STONE = ("concrete", "#948E84")
STONE_DARK = ("concrete", "#7A746B")
BRONZE = ("copper", "#8C5A34")
MARIGOLD = ("light", "#F29E18")
FLAME = ("light", "#FFD24C")


def build():
    parts = []
    # Stepped stone monument base (z=0..240)
    step_1 = s3d.at(s3d.material(s3d.box("monument_step_1", WIDTH, DEPTH, 120), *STONE), z=0)
    step_2 = s3d.at(s3d.material(s3d.box("monument_step_2", WIDTH - 120, DEPTH - 100, 120), *STONE_DARK), z=120)
    parts.extend([step_1, step_2])

    # Central carved stone stele (z=240..1380)
    stele = s3d.at(s3d.material(s3d.box("carved_stone_stele", 420, 260, 1140), *STONE), z=240)
    parts.append(stele)

    # Sunken marigold-petal cross inlay on front face (y = -130)
    cross_v = s3d.at(s3d.material(s3d.box("marigold_cross_v", 90, 24, 420), *MARIGOLD), y=-142, z=620)
    cross_h = s3d.at(s3d.material(s3d.box("marigold_cross_h", 320, 24, 90), *MARIGOLD), y=-142, z=820)
    parts.extend([cross_v, cross_h])

    # Flanking bronze candle sconces with glowing flames
    for side, sx in [("left", -560), ("right", 560)]:
        sconce = s3d.at(s3d.material(s3d.box(f"bronze_sconce_{side}", 140, 140, 220), *BRONZE), x=sx, y=0, z=240)
        candle = s3d.at(s3d.material(s3d.box(f"sconce_candle_{side}", 48, 48, 160), *STONE_DARK), x=sx, y=0, z=460)
        flame = s3d.at(s3d.material(s3d.box(f"sconce_flame_{side}", 36, 36, 60), *FLAME), x=sx, y=0, z=620)
        parts.extend([sconce, candle, flame])

    return s3d.assembly("wf_ddlm_ofrenda_courtyard_stone", *parts)
