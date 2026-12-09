"""Winged neon heart marquee with cyan feather wings (820x70x440mm)."""
import sand3d as s3d

METAL = ("painted_metal", "#22242A")
HEART = ("light", "#FF3878")
CYAN = ("light", "#48E8FF")


def build():
    parts = []
    # Central backing plate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("marquee_backing", 260, 24, 220), *METAL), y=12, z=0))
    # Central neon heart built from two lobes + point
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("heart_lobe_l", 110), *HEART), x=-48, y=-14, z=220))
        parts.append(s3d.at(s3d.material(s3d.sphere("heart_lobe_r", 110), *HEART), x=48, y=-14, z=220))
    parts.append(s3d.at(s3d.material(s3d.wedge("heart_point", 180, 24, 180, top=0), *HEART), y=-14, z=40, rz=180))
    # Symmetrical cyan feather wings
    for side, sx in [("l", -1), ("r", 1)]:
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.box(f"wing_{side}_{i}", 140 - i * 18, 18, 26), *CYAN), x=sx * (180 + i * 12), y=-6, z=120 + i * 34, ry=-sx * 18))
    return s3d.assembly("sd_neon_heart_sign_winged_love_bar_sign", *parts)
