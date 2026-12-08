"""Neon-lit masquerade parade float with glowing domino mask and feather plumes (2700x1250x2450 mm)."""
import sand3d as s3d

DARK = ("painted_metal", "#1B1D22")
NEON_PINK = ("light", "#FF2488")
NEON_CYAN = ("light", "#24E8FF")
NEON_GOLD = ("light", "#FFD242")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    # 4 chrome wheels at z=0
    with s3d.facets(10):
        for wx in (-920, 920):
            for wy in (-560, 560):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 320, 70), *CHROME), x=wx, y=wy, z=160, rx=90))

    # Dark chassis deck at z=220..340
    parts.append(s3d.at(s3d.material(s3d.box("chassis_deck", 2700, 1250, 120), *DARK), z=220))

    # Glowing pink domino mask centerpiece (z=340..1440)
    parts.append(s3d.at(s3d.material(s3d.box("mask_face", 1100, 180, 760), *NEON_PINK), z=420))
    parts.append(s3d.at(s3d.material(s3d.box("mask_eye_l", 260, 220, 140), *NEON_CYAN), x=-260, y=-20, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("mask_eye_r", 260, 220, 140), *NEON_CYAN), x=260, y=-20, z=860))

    # Sweeping gold feather plumes rising to z=2450
    for px in (-820, 820):
        parts.append(s3d.at(s3d.material(s3d.box(f"plume_stem_{px}", 90, 90, 1100), *NEON_GOLD), x=px, z=340))
        parts.append(s3d.at(s3d.material(s3d.box(f"plume_tip_{px}", 220, 140, 420), *NEON_GOLD), x=px, z=1440))
    parts.append(s3d.at(s3d.material(s3d.box("center_crown", 340, 140, 620), *NEON_GOLD), z=1180))

    return s3d.assembly("wf_carnival_float_neon_mask", *parts)
